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

export function summarizePassiveIdle(rows, cursor) {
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
      const start = screenOffAt + SETTLE_MS;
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
    checkpoint: { type: 'string' }, output: { type: 'string' },
  } });
  if (!values.adb || !/^[A-Za-z0-9_.:-]+$/.test(values.serial ?? '') ||
      !['prepare', 'collect'].includes(values.phase)) throw new Error('invalid_scope');
  localArtifact(values.checkpoint);
  if (values.phase === 'collect') localArtifact(values.output);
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
  if (values.phase === 'prepare') {
    const battery = await adb(['shell', 'dumpsys', 'battery']);
    if (!/^\s*(?:AC|USB) powered: true\s*$/m.test(battery)) throw new Error('wired_power_required_before_idle');
    const salt = randomBytes(16).toString('hex');
    const cursor = historyCursor(parseHistory(await history(), salt));
    await writeFile(values.checkpoint, JSON.stringify({ contract_version: 1, salt,
      device: digest(salt, values.serial), boot_count: boot, cursor, fingerprints }) + '\n', { flag: 'wx' });
    process.stdout.write('Passive idle checkpoint is ready. Unplug for four minutes with the screen off, then reconnect.\n');
    return;
  }
  const baseline = JSON.parse(await readFile(values.checkpoint, 'utf8'));
  if (baseline.contract_version !== 1 || !/^[0-9a-f]{32}$/.test(baseline.salt ?? '') ||
      baseline.device !== digest(baseline.salt, values.serial) || baseline.boot_count !== boot) {
    throw new Error('wrong_device_or_boot');
  }
  if (JSON.stringify(fingerprints) !== JSON.stringify(baseline.fingerprints)) throw new Error('main_preservation_changed');
  let report;
  try {
    report = { passed: true, ...summarizePassiveIdle(parseHistory(await history(), baseline.salt), baseline.cursor) };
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
