import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected_stats():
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
    assert REPORT_PATH.exists(), "no report.json found"


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests_correct():
    expected = _expected_stats()
    report = _load_report()
    assert report.get("total_requests") == expected["total_requests"], (
        f"total_requests={report.get('total_requests')!r}, "
        f"expected {expected['total_requests']!r}"
    )


def test_unique_ips_correct():
    expected = _expected_stats()
    report = _load_report()
    assert report.get("unique_ips") == expected["unique_ips"], (
        f"unique_ips={report.get('unique_ips')!r}, expected {expected['unique_ips']!r}"
    )


def test_top_path_correct():
    expected = _expected_stats()
    report = _load_report()
    assert report.get("top_path") == expected["top_path"], (
        f"top_path={report.get('top_path')!r}, expected {expected['top_path']!r}"
    )
