import { execFile as execFileCallback } from 'node:child_process';
import { createHash, randomBytes } from 'node:crypto';
import { readFile, writeFile } from 'node:fs/promises';
import { isAbsolute, relative, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseArgs, promisify } from 'node:util';
import { mainPreservationFingerprint } from './android_qa_preservation.mjs';

const execFile = promisify(execFileCallback);
const SETTLE_MS = 10_000;
const WINDOW_MS = 180_000;
const MAX_CLOCK_BRACKET_MS = 5000;
const PAIRED_RECORDING_MS = 1_800_000;
const ANCHOR_ROWS = 8;
const EDITABLE_TAIL = 2;
const historyLine = /^\s*(0|[+-](?:\d+d)?(?:\d+h)?(?:\d+m)?(?:\d+s)?(?:\d+ms)?)\s+\(\d+\)\s*(.*)$/;
const units = { d: 86_400_000, h: 3_600_000, m: 60_000, s: 1_000, ms: 1 };
const batteryTokens = /(?:^|\s)([+-])(running|screen|screen_doze|plugged)(?=\s|$)/g;

const digest = (...parts) => createHash('sha256').update(parts.join('\0')).digest('hex');

function offsetMillis(text) {
  const magnitude = Array.from(text.matchAll(/(\d+)(ms|d|h|m|s)/g))
    .reduce((sum, [, count, unit]) => sum + Number(count) * units[unit], 0);
  return text.startsWith('-') ? -magnitude : magnitude;
}

export function parseHistory(text, salt) {
  const rows = [];
  for (const line of text.split(/\r?\n/)) {
    const match = historyLine.exec(line);
    if (!match) continue;
    const offset = offsetMillis(match[1]);
    if (!Number.isSafeInteger(offset)) throw new Error('invalid_history_offset');
    const body = match[2].trim();
    const reset = /^(?:RESET:|START\b|SHUTDOWN\b|\*OVERFLOW\*)/.test(body);
    const publicTokens = body.replace(/"(?:\\.|[^"\\])*"/g, '""');
    const state = Object.fromEntries(Array.from(publicTokens.matchAll(batteryTokens),
      ([, sign, key]) => [key, sign === '+']));
    const plug = /(?:^|\s)plug=(\w+)(?=\s|$)/.exec(publicTokens);
    const status = /(?:^|\s)status=(\w+)(?=\s|$)/.exec(publicTokens);
    const level = /^(\d{3})(?:\s|$)/.exec(publicTokens);
    let powerConflict = false;
    if (plug) {
      const plugged = plug[1] !== 'none';
      powerConflict = state.plugged !== undefined && state.plugged !== plugged;
      state.plugged = powerConflict ? undefined : plugged;
    }
    if (status) state.discharging = status[1] === 'discharging';
    if (level) {
      state.level = Number(level[1]);
      if (state.level > 100) throw new Error('invalid_battery_level');
    }
    rows.push({ offset, id: digest(salt, body), reset, powerConflict, state });
  }
  if (!rows.length) throw new Error('missing_battery_history');
  return rows;
}

export function historyCursor(rows) {
  const anchor = rows.slice(-(ANCHOR_ROWS + EDITABLE_TAIL), -EDITABLE_TAIL);
  if (anchor.length !== ANCHOR_ROWS || anchor.some(row => row.reset)) throw new Error('unstable_history_cursor');
  return {
    anchor: anchor.map(row => ({ delta_ms: row.offset - anchor[0].offset, id: row.id })),
    tail_delta_ms: Math.max(...rows.slice(-EDITABLE_TAIL - ANCHOR_ROWS).map(row => row.offset)) - anchor[0].offset,
  };
}

function findWatermark(rows, cursor) {
  if (!Array.isArray(cursor?.anchor) || cursor.anchor.length !== ANCHOR_ROWS ||
      !Number.isSafeInteger(cursor.tail_delta_ms) || cursor.tail_delta_ms < cursor.anchor.at(-1)?.delta_ms) {
    throw new Error('invalid_history_cursor');
  }
  const starts = [];
  for (const [index, row] of rows.entries()) {
    if (cursor.anchor.every(({ id, delta_ms: delta }, i) =>
      rows[index + i]?.id === id && rows[index + i].offset - row.offset === delta)) starts.push(index);
  }
  if (starts.length !== 1) throw new Error('history_cursor_lost_or_ambiguous');
  const [start] = starts;
  return { offset: rows[start].offset + cursor.tail_delta_ms, index: start + ANCHOR_ROWS - 1 };
}

export function screenClockBracket(before, after, lowerMs, upperMs) {
  const watermark = findWatermark(after, historyCursor(before));
  if (!Number.isSafeInteger(lowerMs) || !Number.isSafeInteger(upperMs) || lowerMs < 0 ||
      upperMs < lowerMs || upperMs - lowerMs > MAX_CLOCK_BRACKET_MS) throw new Error('clock_bracket_too_wide');
  const fresh = after.slice(watermark.index + 1).filter(row => row.offset > watermark.offset);
  const off = fresh.filter(row => row.state.screen === false);
  if (off.length !== 1 || fresh.some(row => row.reset || row.powerConflict || row.state.plugged === false || row.state.screen === true)) {
    throw new Error('ambiguous_clock_screen_transition');
  }
  const cursor = historyCursor(after);
  return { cursor, clock: { edge_to_watermark_ms: findWatermark(after, cursor).offset - off[0].offset,
    lower_ms: lowerMs, upper_ms: upperMs } };
}

export function matchPassiveDevice(baseline, serial, boot) {
  return baseline?.contract_version === 1 && /^[0-9a-f]{32}$/.test(baseline.salt ?? '') &&
    baseline.device === digest(baseline.salt, serial) && baseline.boot_count === boot;
}

export function pairedIdleAnchor(rows, baseline, report) {
  const recordingMs = (baseline?.recording_seconds ?? PAIRED_RECORDING_MS / 1000) * 1000;
  const clock = baseline?.clock;
  const finalized = report?.finalized_elapsed_realtime_ms;
  const handoff = report?.passive_idle_handoff_elapsed_realtime_ms;
  if (![30_000, PAIRED_RECORDING_MS].includes(recordingMs) || !clock ||
      !Number.isSafeInteger(clock.edge_to_watermark_ms) || clock.edge_to_watermark_ms < 0 ||
      !Number.isSafeInteger(clock.lower_ms) || !Number.isSafeInteger(clock.upper_ms) ||
      clock.upper_ms < clock.lower_ms || clock.upper_ms - clock.lower_ms > MAX_CLOCK_BRACKET_MS ||
      report?.contract_version !== 1 || report.phase !== 'recorder' || report.paired_run_id !== baseline.salt ||
      report.requested_recording_seconds !== recordingMs / 1000 || report.recorder?.duration_ms < recordingMs ||
      !Number.isFinite(report.recorder?.duration_ms) || !Number.isSafeInteger(finalized) ||
      !Number.isSafeInteger(handoff) || finalized < clock.upper_ms + recordingMs || handoff < finalized) {
    throw new Error('invalid_paired_recording_handoff');
  }
  const edge = findWatermark(rows, baseline.cursor).offset - clock.edge_to_watermark_ms;
  return {
    earliest_handoff_ms: edge + handoff - clock.upper_ms,
    latest_handoff_ms: edge + handoff - clock.lower_ms,
    clock_bracket_ms: clock.upper_ms - clock.lower_ms,
    minimum_recording_ms: recordingMs,
  };
}

export function summarizePassiveIdle(rows, cursor, paired) {
  const watermark = findWatermark(rows, cursor);
  if (rows.slice(watermark.index + 1).some(row => row.reset)) throw new Error('history_discontinuity');
  const epochStart = rows.findLastIndex((row, index) => index <= watermark.index && row.reset) + 1;
  // Android can append the start of a CPU suspend with an earlier elapsed time.
  // Keep the cursor in record order and reconstruct timings within the retained epoch.
  const timeline = rows.slice(epochStart).sort((a, b) => a.offset - b.offset);
  let state = {};
  let unplugAt;
  let screenOffAt;
  let batteryStart;
  let batteryEnd;
  let suspendMs = 0;
  let previousOffset;
  for (const row of timeline) {
    const { offset } = row;
    if (offset <= watermark.offset) {
      Object.assign(state, row.state);
      continue;
    }
    if (row.powerConflict) throw new Error('inconsistent_power_history');
    if (state.plugged === true && row.state.plugged === false) unplugAt ??= offset;
    if (screenOffAt !== undefined) {
      if (paired && paired.earliest_handoff_ms < screenOffAt + (paired.minimum_recording_ms ?? PAIRED_RECORDING_MS)) {
        throw new Error('handoff_precedes_recording_window');
      }
      const start = (paired?.latest_handoff_ms ?? screenOffAt) + SETTLE_MS;
      const end = start + WINDOW_MS;
      if (offset >= start && batteryStart === undefined) batteryStart = state.level;
      if (offset >= end && batteryEnd === undefined) batteryEnd = state.level;
      const overlap = Math.min(offset, end) - Math.max(previousOffset, start);
      if (overlap > 0) {
        if (state.running === undefined) throw new Error('unknown_cpu_state');
        if (!state.running) suspendMs += overlap;
      }
      if (offset < end && (row.state.screen === true || row.state.screen_doze === true ||
          row.state.plugged === true || row.state.discharging === false)) {
        throw new Error('screen_or_power_changed_before_idle_complete');
      }
      if (row.state.plugged === true) {
        if (offset < end || batteryStart === undefined || batteryEnd === undefined) {
          throw new Error('incomplete_idle_window');
        }
        return {
          fixed_idle_window_ms: WINDOW_MS,
          settle_ms: SETTLE_MS,
          observed_cpu_suspend_ms: suspendMs,
          observed_cpu_awake_ms: WINDOW_MS - suspendMs,
          battery_level_percent_before_window_endpoints: [batteryStart, batteryEnd],
          coarse_battery_level_drop_percentage_points: batteryStart - batteryEnd,
          unplugged_screen_off_through_window: true,
          ...(paired ? { anchor: 'recorder_finalization_handoff', clock_bracket_ms: paired.clock_bracket_ms,
            rehearsal_only: paired.minimum_recording_ms === 30_000 } : {}),
          measurement_scope: 'Android battery-history state changes; battery levels are rounded last-reported values',
        };
      }
    } else if (unplugAt !== undefined && row.state.plugged === true) {
      throw new Error('reconnected_before_screen_off');
    }
    Object.assign(state, row.state);
    if (unplugAt !== undefined && screenOffAt === undefined && state.plugged === false &&
        state.discharging === true && state.screen === false && state.screen_doze !== true) {
      screenOffAt = offset;
    }
    previousOffset = offset;
  }
  throw new Error('missing_completed_idle_window');
}

function localArtifact(path) {
  const suffix = relative(resolve('.dart_tool'), resolve(path ?? ''));
  if (!suffix || suffix === '..' || suffix.startsWith('../') || suffix.startsWith('..\\') || isAbsolute(suffix)) {
    throw new Error('artifact_must_stay_in_dart_tool');
  }
  return path;
}

async function main() {
  const { values } = parseArgs({ options: {
    adb: { type: 'string' }, serial: { type: 'string' }, phase: { type: 'string' },
    checkpoint: { type: 'string' }, output: { type: 'string' }, 'recorder-report': { type: 'string' },
    rehearsal: { type: 'boolean' },
  } });
  if (!values.adb || !/^[A-Za-z0-9_.:-]+$/.test(values.serial ?? '') ||
      !['prepare', 'prepare-paired', 'collect'].includes(values.phase)) throw new Error('invalid_scope');
  if (values.rehearsal && values.phase !== 'prepare-paired') throw new Error('rehearsal_requires_paired_preparation');
  localArtifact(values.checkpoint);
  if (values.phase === 'collect') localArtifact(values.output);
  if (values['recorder-report']) localArtifact(values['recorder-report']);
  const adb = async (args, timeout = 30_000) => (await execFile(values.adb,
    ['-s', values.serial, ...args], { timeout, maxBuffer: 16 * 1024 * 1024 })).stdout;
  if ((await adb(['get-state'])).trim() !== 'device' ||
      (await adb(['shell', 'getprop', 'ro.product.model'])).trim() !== 'TECNO LH8n' ||
      (await adb(['shell', 'getprop', 'ro.build.version.sdk'])).trim() !== '34') throw new Error('wrong_or_unready_device');
  const boot = (await adb(['shell', 'settings', 'get', 'global', 'boot_count'])).trim();
  if (!/^\d+$/.test(boot)) throw new Error('boot_count_unavailable');
  const qaServices = await adb(['shell', 'dumpsys', 'activity', 'services', 'io.github.atrx07.traelyx.hardening']);
  if (/RecorderService|PerformanceControlService/.test(qaServices)) throw new Error('isolated_service_active');
  const fingerprints = await mainPreservationFingerprint(adb);
  const history = () => adb(['shell', 'dumpsys', 'batterystats', '--history'], 60_000);
  if (values.phase !== 'collect') {
    const battery = await adb(['shell', 'dumpsys', 'battery']);
    if (!/^\s*(?:AC|USB) powered: true\s*$/m.test(battery)) throw new Error('wired_power_required_before_idle');
    const salt = randomBytes(16).toString('hex');
    const before = parseHistory(await history(), salt);
    let baseline = { contract_version: 1, salt, device: digest(salt, values.serial), boot_count: boot, fingerprints };
    if (values.phase === 'prepare-paired') {
      const powerState = await adb(['shell', 'dumpsys', 'power']);
      if (!/^\s*mWakefulness=Awake\s*$/m.test(powerState)) throw new Error('awake_phone_required_for_clock_calibration');
      const readBootMillis = async () => {
        const value = (await adb(['shell', 'cat', '/proc/uptime'])).split(/\s+/)[0];
        if (!/^\d+\.\d{2}$/.test(value)) throw new Error('boot_clock_unavailable');
        return Math.round(Number(value) * 1000);
      };
      const lower = await readBootMillis();
      try {
        await adb(['shell', 'input', 'keyevent', '223']);
        const after = parseHistory(await history(), salt);
        const upper = (await readBootMillis()) + 10; // /proc/uptime is truncated to centiseconds.
        baseline = { ...baseline, ...screenClockBracket(before, after, lower, upper),
          recording_seconds: values.rehearsal ? 30 : PAIRED_RECORDING_MS / 1000 };
      } finally {
        await adb(['shell', 'input', 'keyevent', '224']);
      }
    } else {
      baseline.cursor = historyCursor(before);
    }
    await writeFile(values.checkpoint, JSON.stringify(baseline) + '\n', { flag: 'wx' });
    process.stdout.write(values.phase === 'prepare-paired' ? 'Paired idle clock calibrated. Keep USB connected while arming the recorder.\n' :
      'Passive idle checkpoint is ready. Unplug for four minutes with the screen off, then reconnect.\n');
    return;
  }
  const baseline = JSON.parse(await readFile(values.checkpoint, 'utf8'));
  if (!matchPassiveDevice(baseline, values.serial, boot)) throw new Error('wrong_device_or_boot');
  if (Boolean(baseline.clock) !== Boolean(values['recorder-report'])) throw new Error('paired_recorder_report_required');
  if (JSON.stringify(fingerprints) !== JSON.stringify(baseline.fingerprints)) throw new Error('main_preservation_changed');
  let report;
  try {
    const rows = parseHistory(await history(), baseline.salt);
    const recorder = baseline.clock ? JSON.parse(await readFile(values['recorder-report'], 'utf8')) : undefined;
    const anchor = recorder ? pairedIdleAnchor(rows, baseline, recorder) : undefined;
    report = { passed: true, ...summarizePassiveIdle(rows, baseline.cursor, anchor) };
    if (recorder) report.paired_recording_passed = recorder.passed === true && recorder.fixture_validation_pending !== true;
  } catch (error) {
    report = { passed: false, failed_stage: /^[a-z_]+$/.test(error.message) ? error.message : 'history_unreadable' };
  }
  report = { contract_version: 1, phase: 'passive_idle', ...report, ordinary_app_fingerprints_match: true };
  await writeFile(values.output, JSON.stringify(report, null, 2) + '\n', { flag: 'wx' });
  process.stdout.write(JSON.stringify(report) + '\n');
  if (!report.passed) process.exitCode = 1;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch(error => {
    process.stderr.write(`Passive idle operator failed: ${/^[a-z_]+$/.test(error.message) ? error.message : 'command_failed'}.\n`);
    process.exitCode = 1;
  });
}
