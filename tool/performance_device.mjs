import { execFile as callback } from 'node:child_process';
import { promisify } from 'node:util';
import { readFile, writeFile } from 'node:fs/promises';
import { resolve, relative, isAbsolute } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mainPreservationFingerprint } from './android_qa_preservation.mjs';
import { summarizeDevicePhase } from './performance_math.mjs';
import { matchPassiveDevice } from './passive_idle.mjs';

const execFile = promisify(callback);
const qa = 'io.github.atrx07.traelyx.hardening';
const runner = `${qa}.test/io.github.atrx07.traelyx.recorder.RecorderPerformanceInstrumentation`;
const measurementPhases = ['replay', 'recorder', 'idle'];

function localArtifact(path) {
  const suffix = relative(resolve('.dart_tool'), resolve(path ?? ''));
  if (!suffix || suffix.startsWith('..') || isAbsolute(suffix)) throw new Error('artifact_must_stay_in_dart_tool');
  return path;
}

export async function inspectPairedFixture(adb, pairedRunId) {
  const services = await adb(['shell', 'dumpsys', 'activity', 'services', qa]);
  if (/PerformanceControlService|RecorderService/.test(services)) throw new Error('paired_controller_still_active');
  const battery = await adb(['shell', 'dumpsys', 'battery']);
  if (!/^\s*(?:AC|USB) powered: true\s*$/m.test(battery)) throw new Error('paired_inspection_requires_reconnect');
  const result = await adb(['shell', 'am', 'instrument', '-w', '-r', '-e', 'phase', 'inspect', runner], 180_000);
  const reports = [...result.matchAll(/^M8_PERFORMANCE_RESULT=(\{[^\r\n]+\})\r*$/gm)];
  if (reports.length !== 1) throw new Error('missing_paired_fixture_inspection');
  const inspection = JSON.parse(reports[0][1]);
  if (inspection.contract_version !== 1 || inspection.phase !== 'inspect' ||
      inspection.paired_run_id !== pairedRunId || typeof inspection.passed !== 'boolean') {
    throw new Error('invalid_paired_fixture_inspection');
  }
  if (inspection.passed && (!inspection.recording_window_quality || !Number.isSafeInteger(inspection.chunks) ||
      inspection.chunks <= 0 || inspection.recorder_error !== null || inspection.corrupt_chunks !== 0 ||
      inspection.orphaned_writes !== 0 || inspection.ordering_violations !== 0)) {
    throw new Error('invalid_paired_fixture_inspection');
  }
  return inspection;
}

async function main() {
  const options = {};
  for (let index = 2; index < process.argv.length; index += 2) {
    const key = process.argv[index];
    if (!['--adb', '--serial', '--phase', '--checkpoint', '--output', '--recording-seconds', '--paired-checkpoint'].includes(key) || !process.argv[index + 1]) {
      throw new Error('invalid_arguments');
    }
    options[key.slice(2)] = process.argv[index + 1];
  }
  if (!options.adb || !/^[A-Za-z0-9_.:-]+$/.test(options.serial ?? '') ||
      ![...measurementPhases, 'collect'].includes(options.phase)) throw new Error('invalid_scope');
  if (options['recording-seconds'] !== undefined &&
      (options.phase !== 'recorder' || !['30', '600', '1800'].includes(options['recording-seconds']))) throw new Error('invalid_recording_duration');
  if ((options['paired-checkpoint'] && (options.phase !== 'recorder' || !['30', '1800'].includes(options['recording-seconds']))) ||
      (options['recording-seconds'] === '30' && !options['paired-checkpoint'])) {
    throw new Error('paired_recording_duration_requires_matching_checkpoint');
  }
  localArtifact(options.checkpoint);
  if (options.output) localArtifact(options.output);
  const adb = async (args, timeout = 20000) => (await execFile(options.adb, ['-s', options.serial, ...args],
    { timeout, maxBuffer: 16 * 1024 * 1024 })).stdout;
  if ((await adb(['get-state'])).trim() !== 'device' ||
      (await adb(['shell', 'getprop', 'ro.product.model'])).trim() !== 'TECNO LH8n' ||
      (await adb(['shell', 'getprop', 'sys.boot_completed'])).trim() !== '1') throw new Error('wrong_or_unready_device');
  let baseline;
  if (options.phase === 'collect') {
    baseline = JSON.parse(await readFile(options.checkpoint, 'utf8'));
  } else {
    baseline = { contract_version: 1, phase: options.phase, fingerprints: await mainPreservationFingerprint(adb) };
    if (options['paired-checkpoint']) {
      const paired = JSON.parse(await readFile(localArtifact(options['paired-checkpoint']), 'utf8'));
      const boot = (await adb(['shell', 'settings', 'get', 'global', 'boot_count'])).trim();
      if (!paired.clock || !matchPassiveDevice(paired, options.serial, boot) ||
          (paired.recording_seconds ?? 1800) !== Number(options['recording-seconds']) ||
          JSON.stringify(paired.fingerprints) !== JSON.stringify(baseline.fingerprints)) {
        throw new Error('invalid_paired_idle_baseline');
      }
      const files = await adb(['shell', 'run-as', qa, 'ls', 'no_backup']);
      if (/(?:^|\r?\n)performance-(?:progress|recorder-(?:result|checkpoint|journal))-v1\.json(?:\r?\n|$)/.test(files)) {
        throw new Error('recorder_evidence_already_present');
      }
      baseline.paired_run_id = paired.salt;
    }
    await writeFile(options.checkpoint, JSON.stringify(baseline), { flag: 'wx' });
    process.stdout.write(`Starting isolated profile QA ${options.phase}; main recorder/Guardian/preferences fingerprinted.\n`);
    if (options.phase === 'recorder' || options.phase === 'idle') {
      const idleOnly = options.phase === 'idle';
      const progress = idleOnly ? 'performance-idle-progress-v1.json' : 'performance-progress-v1.json';
      if (idleOnly) {
        let files = '';
        try { files = await adb(['shell', 'run-as', qa, 'ls', 'no_backup']); }
        catch (error) { if (!String(error.stderr).includes('No such file or directory')) throw error; }
        if (/performance-(?:idle-(?:progress|result)|idle_only_baseline-partial)-v1\.json/.test(files)) {
          throw new Error('idle_evidence_already_present');
        }
      }
      await adb(['shell', 'input', 'keyevent', '224']);
      await adb(['shell', 'am', 'start', '-W', '-n',
        `${qa}/io.github.atrx07.traelyx.recorder.PerformanceControlActivity`,
        '-a', `io.github.atrx07.traelyx.PERFORMANCE_START${idleOnly ? '_IDLE' : ''}`,
        ...(idleOnly ? [] : ['--ei', 'recording_seconds', options['recording-seconds'] ?? '600']),
        ...(baseline.paired_run_id ? ['--es', 'paired_run_id', baseline.paired_run_id] : [])]);
      const deadline = Date.now() + 45000;
      while (Date.now() < deadline) {
        let state;
        try { state = JSON.parse(await adb(['shell', 'run-as', qa, 'cat', `no_backup/${progress}`])); }
        catch { state = {}; }
        if (baseline.paired_run_id && state.paired_run_id !== baseline.paired_run_id) {
          await new Promise(resolve => setTimeout(resolve, 500));
          continue;
        }
        if (state.stage === 'ready_to_unplug_and_lock') {
          process.stdout.write('Independent QA controller ready. Wait for Codex instructions, then unplug and manually lock. No instrumentation/ADB connection is required for the measurement.\n');
          return;
        }
        if (state.stage === 'failed') throw new Error('controller_failed_before_unplug');
        await new Promise(resolve => setTimeout(resolve, 500));
      }
      throw new Error('controller_not_ready');
    }
    try {
      await adb(['shell', 'am', 'instrument', '-w', '-r', '-e', 'phase', options.phase, runner],
        options.phase === 'recorder' ? 1200000 : 180000);
    } catch (error) {
      throw new Error('instrumentation_transport_failed');
    }
  }
  if (baseline.contract_version !== 1 || !measurementPhases.includes(baseline.phase) ||
      !Array.isArray(baseline.fingerprints)) throw new Error('invalid_checkpoint');
  let reportText;
  try {
    reportText = await adb(['shell', 'run-as', qa, 'cat', `no_backup/performance-${baseline.phase}-result-v1.json`]);
  } catch (error) {
    if (!String(error.stderr).includes('No such file or directory')) throw error;
    if (baseline.phase === 'recorder') {
      reportText = await adb(['shell', 'run-as', qa, 'cat', 'no_backup/performance-recorder-checkpoint-v1.json']);
    } else if (baseline.phase === 'idle') {
      const partial = JSON.parse(await adb(['shell', 'run-as', qa, 'cat',
        'no_backup/performance-idle_only_baseline-partial-v1.json']));
      if (partial.contract_version !== 1 || !partial.samples?.length) throw new Error('invalid_idle_checkpoint');
      reportText = JSON.stringify({ contract_version: 1, phase: 'idle', passed: false,
        failed_stage: 'idle_not_completed', instrumented_idle_partial: partial });
    } else {
      throw error;
    }
  }
  const report = JSON.parse(reportText);
  if (report.contract_version !== 1 || report.phase !== baseline.phase || typeof report.passed !== 'boolean') {
    throw new Error('invalid_device_report');
  }
  if (baseline.paired_run_id && report.paired_run_id !== baseline.paired_run_id) throw new Error('wrong_paired_recorder_report');
  if (JSON.stringify(baseline.fingerprints) !== JSON.stringify(await mainPreservationFingerprint(adb))) {
    throw new Error('main_preservation_changed');
  }
  if (report.fixture_validation_pending === true && baseline.paired_run_id &&
      Number.isSafeInteger(report.finalized_elapsed_realtime_ms)) {
    try {
      report.post_reconnect_fixture_inspection = await inspectPairedFixture(adb, baseline.paired_run_id);
      report.fixture_validation_pending = !report.post_reconnect_fixture_inspection.passed;
      if (!report.fixture_validation_pending) {
        report.recording_window_quality = report.post_reconnect_fixture_inspection.recording_window_quality;
      }
    } catch (error) {
      report.fixture_inspection_error = /^[a-z_]+$/.test(error.message) ? error.message : 'paired_fixture_inspection_failed';
    }
    if (JSON.stringify(baseline.fingerprints) !== JSON.stringify(await mainPreservationFingerprint(adb))) {
      throw new Error('main_preservation_changed');
    }
  }
  if (report.fixture_validation_pending === true) {
    report.passed = false;
    report.failed_stage ??= 'post_reconnect_fixture_validation';
  }
  report.main_recorder_guardian_preferences_preserved = true;
  if (report.passed && baseline.phase === 'recorder') {
    report.summary = { recorder: summarizeDevicePhase(report.recorder) };
    if (!baseline.paired_run_id) report.summary.idle = summarizeDevicePhase(report.instrumented_idle);
  }
  if (report.passed && baseline.phase === 'idle') {
    report.summary = { idle: summarizeDevicePhase(report.instrumented_idle) };
  }
  if (!options.output) throw new Error('missing_output');
  await writeFile(options.output, JSON.stringify(report, null, 2) + '\n', { flag: 'wx' });
  process.stdout.write(JSON.stringify({ phase: report.phase, passed: report.passed,
    failed_stage: report.failed_stage, preserved: true,
    fixture_verified_after_reconnect: report.post_reconnect_fixture_inspection?.passed,
    summary: report.summary }) + '\n');
  if (!report.passed) process.exitCode = 1;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch(error => {
    process.stderr.write(`Performance operator failed: ${/^[a-z_]+$/.test(error.message) ? error.message : 'command_failed'}.\n`);
    process.exitCode = 1;
  });
}
