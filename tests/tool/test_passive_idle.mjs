import assert from 'node:assert/strict';
import test from 'node:test';
import { historyCursor, pairedIdleAnchor, parseHistory, screenClockBracket, summarizePassiveIdle } from '../../tool/passive_idle.mjs';
import { inspectPairedFixture } from '../../tool/performance_device.mjs';

const salt = 'fixture';
const initial = [
  [0, 'RESET:TIME: 2026-12-21-12-00-00'],
  [1, '033 status=charging plug=usb +running +screen +plugged'],
  ...Array.from({ length: 11 }, (_, index) => [1000 + index * 500, `033 event="example-${index}"`]),
];
const events = [
  [21_000, '033 status=discharging plug=none -plugged'],
  [23_000, '033 -screen'],
  [34_000, '033 -running'],
  [214_000, '033 +running'],
  [218_000, '033 +screen'],
  [220_000, '033 status=charging plug=usb +plugged'],
];

function decode(records, rebase = 0) {
  return parseHistory(records.map(([time, body]) => `  +${time + rebase}ms (4) ${body}`).join('\n'), salt);
}

const cursor = historyCursor(decode(initial));

test('reconstructs the 180-second screen-off window across CPU suspend', () => {
  const summary = summarizePassiveIdle(decode([...initial, ...events]), cursor);
  assert.equal(summary.observed_cpu_suspend_ms, 179_000);
  assert.equal(summary.observed_cpu_awake_ms, 1000);
  assert.deepEqual(summary.battery_level_percent_before_window_endpoints, [33, 33]);
  assert.equal(summary.unplugged_screen_off_through_window, true);
});

test('anchors the same sequence after history rebases and coalesces its mutable tail', () => {
  const truncated = initial.slice(1, -2);
  const summary = summarizePassiveIdle(decode([...truncated, ...events], 8000), cursor);
  assert.equal(summary.observed_cpu_suspend_ms, 179_000);
});

test('charges or screen wake before the end invalidate the measurement', () => {
  for (const interruption of ['033 +screen', '033 +screen_doze', '033 status=charging plug=ac +plugged']) {
    assert.throws(() => summarizePassiveIdle(decode([...initial, ...events.slice(0, 3),
      [100_000, interruption], ...events.slice(3)]), cursor), /screen_or_power_changed_before_idle_complete/);
  }
});

test('does not count keywords inside quoted app or wake-lock labels as power events', () => {
  const summary = summarizePassiveIdle(decode([...initial, ...events.slice(0, 3),
    [100_000, '033 event="private +screen +plugged status=charging +running"'], ...events.slice(3)]), cursor);
  assert.equal(summary.observed_cpu_suspend_ms, 179_000);
  assert.ok(!JSON.stringify(summary).includes('private'));
});

test('rejects a missing checkpoint match, history reset and missing reconnect', () => {
  assert.throws(() => summarizePassiveIdle(decode(events), cursor), /history_cursor_lost_or_ambiguous/);
  assert.throws(() => summarizePassiveIdle(decode([...initial, [20_000, 'START'], ...events]), cursor), /history_discontinuity/);
  assert.throws(() => summarizePassiveIdle(decode([...initial, ...events.slice(0, 5)]), cursor), /missing_completed_idle_window/);
});

test('uses battery state from before a charging event on the exact endpoint', () => {
  const powerAtEnd = [...events.slice(0, 3), [200_000, '032 +running'],
    [213_000, '034 status=charging plug=ac +plugged +screen']];
  const summary = summarizePassiveIdle(decode([...initial, ...powerAtEnd]), cursor);
  assert.deepEqual(summary.battery_level_percent_before_window_endpoints, [33, 32]);
  assert.equal(summary.observed_cpu_suspend_ms, 166_000);
});

test('rejects an idle window with no known CPU state', () => {
  const withoutCpuTransitions = initial.map(([time, body]) => [time, body.replace(' +running', '')]);
  assert.throws(() => summarizePassiveIdle(decode([...withoutCpuTransitions, ...events.slice(0, 2),
    ...events.slice(3)]), historyCursor(decode(withoutCpuTransitions))), /unknown_cpu_state/);
});

test('handles mixed-unit history offsets and counts only the part of a suspend inside the window', () => {
  const example = [
    '  +20s (8) 033 status=discharging plug=none -plugged',
    '  +21s018ms (3) 033 -screen',
    '  +30s876ms (2) 033 -running',
    '  +47s700ms (4) 033 +running',
    '  +58s407ms (2) 033 -running',
    '  +4m35s453ms (4) 033 +running +screen',
    '  +4m39s121ms (6) 033 status=charging plug=usb +plugged',
  ];
  const prior = initial.map(([time, body]) => `  +${time}ms (4) ${body}`);
  const summary = summarizePassiveIdle(parseHistory([...prior, ...example].join('\r\n'), salt), cursor);
  assert.equal(summary.observed_cpu_suspend_ms, 169_293);
  assert.equal(summary.observed_cpu_awake_ms, 10_707);
});

test('requires consistent power tokens in the measured cycle while tolerating older conflicts', () => {
  const prior = [initial[0], [1, '033 plug=none +plugged'],
    [2, '033 status=charging plug=usb +running +screen +plugged'], ...initial.slice(2)];
  const localCursor = historyCursor(decode(prior));
  assert.equal(summarizePassiveIdle(decode([...prior, ...events]), localCursor).observed_cpu_suspend_ms, 179_000);
  assert.throws(() => summarizePassiveIdle(decode([...prior, ...events.slice(0, 3),
    [100_000, '033 plug=none +plugged'], ...events.slice(3)]), localCursor), /inconsistent_power_history/);
});

test('places a retroactive running-state transition on its elapsed timestamp', () => {
  const summary = summarizePassiveIdle(decode([...initial, ...events.slice(0, 2),
    [35_000, '033 event="power history update"'], ...events.slice(2)]), cursor);
  assert.equal(summary.observed_cpu_suspend_ms, 179_000);
});

const calibration = [...initial, [7000, '033 -screen']];
const pairedBaseline = { salt, ...screenClockBracket(decode(initial), decode(calibration), 100_000, 100_400) };
const finalized = {
  contract_version: 1, phase: 'recorder', paired_run_id: salt, requested_recording_seconds: 1800,
  recorder: { duration_ms: 1_807_000 }, finalized_elapsed_realtime_ms: 1_922_000,
  passive_idle_handoff_elapsed_realtime_ms: 1_923_000,
};
const pairedEvents = [
  [9000, '033 +screen'],
  [21_000, '033 status=discharging plug=none -plugged'],
  [23_000, '033 -screen'],
  [1_842_000, '033 -running'],
  [2_012_000, '033 +running'],
  [2_023_000, '033 +screen'],
  [2_024_000, '033 status=charging plug=usb +plugged'],
];

test('places paired idle after the latest possible recorder handoff using the rebased clock', () => {
  const rows = decode([...calibration, ...pairedEvents], 8000);
  const anchor = pairedIdleAnchor(rows, pairedBaseline, finalized);
  assert.deepEqual(anchor, { earliest_handoff_ms: 1_837_600, latest_handoff_ms: 1_838_000,
    clock_bracket_ms: 400, minimum_recording_ms: 1_800_000 });
  const result = summarizePassiveIdle(rows, pairedBaseline.cursor, anchor);
  assert.equal(result.anchor, 'recorder_finalization_handoff');
  assert.equal(result.clock_bracket_ms, 400);
  assert.equal(result.observed_cpu_suspend_ms, 170_000);
});

test('rejects missing or mismatched native handoff and an ambiguous calibration', () => {
  const rows = decode([...calibration, ...pairedEvents]);
  assert.throws(() => pairedIdleAnchor(rows, pairedBaseline, { ...finalized, paired_run_id: 'other' }), /invalid_paired_recording_handoff/);
  assert.throws(() => pairedIdleAnchor(rows, pairedBaseline, { ...finalized, passive_idle_handoff_elapsed_realtime_ms: undefined }), /invalid_paired_recording_handoff/);
  assert.throws(() => screenClockBracket(decode(initial), decode(calibration), 100_000, 106_000), /clock_bracket_too_wide/);
  assert.throws(() => screenClockBracket(decode(initial), decode([...calibration, [7200, '033 -screen']]),
    100_000, 100_400), /ambiguous_clock_screen_transition/);
});

test('rejects early wake or reconnect even if the earlier idle-only interval would pass', () => {
  for (const text of ['033 +screen', '033 plug=usb status=charging +plugged']) {
    const rows = decode([...calibration, ...pairedEvents.slice(0, 4), [2_000_000, text], ...pairedEvents.slice(4)]);
    assert.throws(() => summarizePassiveIdle(rows, pairedBaseline.cursor, pairedIdleAnchor(rows, pairedBaseline, finalized)),
      /screen_or_power_changed_before_idle_complete/);
  }
});

test('binds a short recording to a rehearsal checkpoint and labels its idle result', () => {
  const events = [
    ...pairedEvents.slice(0, 3), [70_000, '033 -running'], [246_000, '033 +running'],
    [254_000, '033 +screen'], [255_000, '033 status=charging plug=usb +plugged'],
  ];
  const rows = decode([...calibration, ...events]);
  const short = { ...finalized, requested_recording_seconds: 30, recorder: { duration_ms: 30_100 },
    finalized_elapsed_realtime_ms: 150_500, passive_idle_handoff_elapsed_realtime_ms: 151_000 };
  assert.throws(() => pairedIdleAnchor(rows, pairedBaseline, short), /invalid_paired_recording_handoff/);
  const anchor = pairedIdleAnchor(rows, { ...pairedBaseline, recording_seconds: 30 }, short);
  const result = summarizePassiveIdle(rows, pairedBaseline.cursor, anchor);
  assert.equal(result.rehearsal_only, true);
  assert.equal(result.observed_cpu_suspend_ms, 176_000);
});

test('the paired inspector waits for stopped services and verifies the matching owned recording', async () => {
  const quality = { duration_seconds: 30.1, accelerometer_samples: 3100, gyroscope_samples: 3100 };
  const valid = { contract_version: 1, phase: 'inspect', paired_run_id: 'sample', passed: true, chunks: 31,
    corrupt_chunks: 0, orphaned_writes: 0, ordering_violations: 0, recorder_error: null, recording_window_quality: quality };
  const fake = (services, inspection, powered = true) => async args => {
    if (args[2] === 'activity') return services;
    if (args[2] === 'battery') return `  USB powered: ${powered}\r\n`;
    assert.equal(args[7], 'inspect');
    return `\r\nM8_PERFORMANCE_RESULT=${JSON.stringify(inspection)}\r\n`;
  };
  await assert.rejects(inspectPairedFixture(fake('PerformanceControlService', valid), 'sample'), /paired_controller_still_active/);
  await assert.rejects(inspectPairedFixture(fake('', valid, false), 'sample'), /paired_inspection_requires_reconnect/);
  await assert.rejects(inspectPairedFixture(fake('', { ...valid, paired_run_id: 'earlier' }), 'sample'), /invalid_paired_fixture_inspection/);
  await assert.rejects(inspectPairedFixture(fake('', { ...valid, corrupt_chunks: 1 }), 'sample'), /invalid_paired_fixture_inspection/);
  assert.deepEqual(await inspectPairedFixture(fake('', valid), 'sample'), valid);
});
