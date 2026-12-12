import re
from collections import Counter
from typing import Iterable

LOG_PATTERN = re.compile(
    r"^\S+\s+\S+\s+(?P<level>[A-Z]+)\s+(?P<service>\S+)\s+(?P<message>.+)$"
)


def parse_log_lines(lines: Iterable[str]) -> dict:
    level_counts = Counter()
    error_messages = Counter()
    total_lines = 0
    unmatched_lines = 0

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        total_lines += 1
        match = LOG_PATTERN.match(line)
        if not match:
            unmatched_lines += 1
            continue

        level = match.group("level")
        message = match.group("message").strip()
        level_counts[level] += 1

        if level == "ERROR":
            error_messages[message] += 1

    return {
        "total_lines": total_lines,
        "unmatched_lines": unmatched_lines,
        "level_counts": dict(level_counts),
        "top_errors": error_messages.most_common(5),
    }


def analyze_log_file(file_path: str) -> dict:
    with open(file_path, "r", encoding="utf-8") as handle:
        return parse_log_lines(handle)
