import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tool.validate_pilot_summary import validate_attachment


SUMMARY = {
    "format": "traelyx.redacted_trip_summary",
    "format_version": 1,
    "privacy_class": "redacted_summary",
    "contains_precise_location": False,
    "contains_raw_telemetry": False,
    "duration_millis": 32251,
    "distance_meters": 14.602,
    "completion_state": "verified",
    "recovery_state": "not_assessed",
    "integrity_state": "limited",
    "telemetry_schema_version": 1,
    "event_count": 0,
    "overall_score": None,
    "score_eligibility": None,
    "scoring_version": None,
}


class PilotSummaryTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "traelyx-redacted-trip-summary.json"

    def write_summary(self, **changes):
        self.path.write_text(json.dumps(SUMMARY | changes), encoding="utf-8")

    def test_accepts_unscored_and_complete_scored_summaries(self):
        self.write_summary()
        validate_attachment(self.path)
        self.write_summary(overall_score=75, score_eligibility="verified", scoring_version="v1.0")
        validate_attachment(self.path)

    def test_rejects_private_fields_even_when_a_privacy_flag_is_false(self):
        for key in ("coordinates", "trip_id", "device_serial", "raw_telemetry", "start_time"):
            with self.subTest(key=key):
                self.write_summary(**{key: "synthetic"})
                with self.assertRaises(ValueError):
                    validate_attachment(self.path)

    def test_rejects_wrong_types_bounds_and_incomplete_scores(self):
        for changes in (
            {"contains_precise_location": True}, {"contains_raw_telemetry": 0},
            {"format_version": True}, {"format_version": 2}, {"completion_state": []},
            {"duration_millis": 2**63}, {"distance_meters": float("nan")},
            {"distance_meters": 10**1000}, {"telemetry_schema_version": 0},
            {"event_count": -1}, {"overall_score": 70},
            {"overall_score": float("inf"), "score_eligibility": "verified", "scoring_version": "v1"},
            {"overall_score": 70, "score_eligibility": "verified", "scoring_version": "bad version"},
        ):
            with self.subTest(changes=changes):
                self.write_summary(**changes)
                with self.assertRaises(ValueError):
                    validate_attachment(self.path)

    def test_rejects_duplicate_keys_malformed_inputs_and_precise_archive(self):
        duplicate = json.dumps(SUMMARY).replace("{", '{"contains_precise_location": true, ', 1)
        for raw in (b"\xff", b"{" * 1100, b" " * 4097, duplicate.encode("utf-8")):
            self.path.write_bytes(raw)
            with self.assertRaises((ValueError, RecursionError)):
                validate_attachment(self.path)
        precise = self.path.with_suffix(".tripdebug")
        precise.write_bytes(b"PK\x03\x04")
        with self.assertRaises(ValueError):
            validate_attachment(precise)
