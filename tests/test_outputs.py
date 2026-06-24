import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: /app/report.json exists."""
    assert Path("/app/report.json").exists()


def test_report_schema():
    """Success criterion 2: valid JSON with exactly total_requests, unique_ips, top_path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 3: total_requests equals the number of non-empty log lines."""
    data = json.loads(Path("/app/report.json").read_text())
    lines = [
        line
        for line in Path("/app/access.log").read_text().splitlines()
        if line.strip()
    ]
    assert data["total_requests"] == len(lines)


def test_unique_ips():
    """Success criterion 4: unique_ips equals the count of distinct client IPs."""
    data = json.loads(Path("/app/report.json").read_text())
    ips = {
        line.split()[0]
        for line in Path("/app/access.log").read_text().splitlines()
        if line.strip()
    }
    assert data["unique_ips"] == len(ips)


def test_top_path():
    """Success criterion 5: top_path is the most frequent URI path (earliest on ties)."""
    import re
    from collections import Counter

    pattern = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')
    paths = Counter()
    for line in Path("/app/access.log").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        match = pattern.search(line)
        if match:
            paths[match.group(1)] += 1

    expected = paths.most_common(1)[0][0]
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == expected
