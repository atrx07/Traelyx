"""Check an emailed Traelyx redacted trip summary before pilot triage."""

import argparse
import json
from pathlib import Path
import re
import sys


MAX_BYTES = 4096
HEADER = {
    "format": "traelyx.redacted_trip_summary",
    "format_version": 1,
    "privacy_class": "redacted_summary",
    "contains_precise_location": False,
    "contains_raw_telemetry": False,
}
EVIDENCE_FIELDS = {"completion_state", "recovery_state", "integrity_state"}
EVIDENCE_STATES = {"verified", "limited", "review_required", "unavailable", "not_assessed"}
FIELD_NAMES = HEADER.keys() | EVIDENCE_FIELDS | {
    "duration_millis",
    "distance_meters",
    "telemetry_schema_version",
    "event_count",
    "overall_score",
    "score_eligibility",
    "scoring_version",
}
VERSION_PATTERN = re.compile(r"[A-Za-z0-9._-]{1,64}")


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Duplicate field")
    return fields


def is_nonnegative_number(value: object) -> bool:
    return type(value) in (int, float) and 0 <= value <= sys.float_info.max


def validate_attachment(path: Path) -> None:
    if path.suffix.lower() != ".json" or not path.is_file():
        raise ValueError("Expected a local JSON file")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Attachment exceeds size limit")

    payload = json.loads(data.decode("utf-8"), object_pairs_hook=unique_object)
    if not isinstance(payload, dict) or payload.keys() != FIELD_NAMES:
        raise ValueError("Unexpected field set")
    if any(type(payload[key]) is not type(value) or payload[key] != value
           for key, value in HEADER.items()):
        raise ValueError("Unexpected format or privacy class")
    if any(not isinstance(payload[key], str) or payload[key] not in EVIDENCE_STATES
           for key in EVIDENCE_FIELDS):
        raise ValueError("Unexpected evidence state")

    duration = payload["duration_millis"]
    distance = payload["distance_meters"]
    version = payload["telemetry_schema_version"]
    count = payload["event_count"]
    if duration is not None and (type(duration) is not int or not 0 <= duration < 2**63):
        raise ValueError("Invalid duration")
    if distance is not None and not is_nonnegative_number(distance):
        raise ValueError("Invalid distance")
    if type(version) is not int or not 1 <= version < 2**31:
        raise ValueError("Invalid telemetry schema version")
    if type(count) is not int or not 0 <= count < 2**31:
        raise ValueError("Invalid event count")

    score = payload["overall_score"]
    eligibility = payload["score_eligibility"]
    scoring_version = payload["scoring_version"]
    if score is None and eligibility is None and scoring_version is None:
        return
    if (type(score) not in (float, int) or not 0 <= score <= 100
            or not isinstance(eligibility, str) or eligibility not in EVIDENCE_STATES
            or not isinstance(scoring_version, str) or not VERSION_PATTERN.fullmatch(scoring_version)):
        raise ValueError("Invalid score group")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attachment", type=Path)
    attachment = parser.parse_args().attachment
    try:
        validate_attachment(attachment)
    except (OSError, ValueError, RecursionError):
        print("Attachment rejected. Use the redacted summary JSON export from Traelyx.")
        return 1
    print("Attachment matches the redacted trip summary v1 format.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
