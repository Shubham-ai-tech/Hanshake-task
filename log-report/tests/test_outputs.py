import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected_stats():
    """Compute ground truth from the access log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1
    top_path = paths.most_common(1)[0][0]
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def test_report_exists():
    """Instruction criterion (implicit): Report file must exist at /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found"


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    """Instruction criterion (implicit): Report must be a valid JSON object with exactly the required keys."""
    content = REPORT_PATH.read_text()
    report = json.loads(content)
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"report must have exactly these keys: total_requests, unique_ips, top_path. "
        f"Got: {set(report.keys())}"
    )


def test_total_requests_correct():
    """Instruction criterion 1: total_requests (integer) — the count of non-empty lines in the access log."""
    expected = _expected_stats()
    report = _load_report()
    assert isinstance(report.get("total_requests"), int), (
        f"total_requests must be an integer, got {type(report.get('total_requests'))}"
    )
    assert report["total_requests"] == expected["total_requests"], (
        f"total_requests={report['total_requests']}, expected {expected['total_requests']}"
    )


def test_unique_ips_correct():
    """Instruction criterion 2: unique_ips (integer) — the count of distinct client IP addresses (first field of each line)."""
    expected = _expected_stats()
    report = _load_report()
    assert isinstance(report.get("unique_ips"), int), (
        f"unique_ips must be an integer, got {type(report.get('unique_ips'))}"
    )
    assert report["unique_ips"] == expected["unique_ips"], (
        f"unique_ips={report['unique_ips']}, expected {expected['unique_ips']}"
    )


def test_top_path_correct():
    """Instruction criterion 3: top_path (string) — the HTTP request path that appears most frequently."""
    expected = _expected_stats()
    report = _load_report()
    assert isinstance(report.get("top_path"), str), (
        f"top_path must be a string, got {type(report.get('top_path'))}"
    )
    assert report["top_path"] == expected["top_path"], (
        f"top_path={report['top_path']!r}, expected {expected['top_path']!r}"
    )
