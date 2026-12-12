import argparse
import json
import sys
from auditor.analyzer import analyze_log_file


def format_text_report(summary: dict, source: str) -> str:
    lines = [
        f"Log Audit Report: {source}",
        f"Total lines processed: {summary['total_lines']}",
        f"Unmatched lines: {summary['unmatched_lines']}",
        "Severity counts:",
    ]
    for level, count in sorted(summary["level_counts"].items()):
        lines.append(f"  - {level}: {count}")

    lines.append("Top errors:")
    if summary["top_errors"]:
        for message, count in summary["top_errors"]:
            lines.append(f"  - ({count}x) {message}")
    else:
        lines.append("  - None")

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Analyze log files for severity counts and top errors."
    )
    parser.add_argument("logfile", help="Path to the .log file to analyze")
    parser.add_argument("--json", action="store_true", help="Print output as JSON")
    parser.add_argument("--output", help="Optional path to write JSON summary")
    args = parser.parse_args(argv)

    try:
        summary = analyze_log_file(args.logfile)
    except OSError as exc:
        print(f"Error reading file '{args.logfile}': {exc}", file=sys.stderr)
        return 1

    if args.output:
        with open(args.output, "w", encoding="utf-8") as out_file:
            json.dump(summary, out_file, indent=2)

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(format_text_report(summary, args.logfile))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
