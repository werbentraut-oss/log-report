import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    assert REPORT_PATH.is_file(), "report.json is not a regular file"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"

    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"report.json is not valid JSON: {exc}") from exc


def test_report_is_json_object():
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_exact_keys():
    report = load_report()
    assert set(report) == set(EXPECTED), (
        f"expected exactly these keys: {sorted(EXPECTED)}, "
        f"got: {sorted(report)}"
    )


def test_report_values_are_correct():
    report = load_report()
    assert report == EXPECTED, f"expected {EXPECTED}, got {report}"