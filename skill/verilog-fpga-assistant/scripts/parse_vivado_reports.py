#!/usr/bin/env python3
"""Extract a compact markdown and JSON summary from Vivado logs/reports."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def read_optional(path_text: str | None) -> tuple[str, bool]:
    if not path_text:
        return "", False
    path = Path(path_text)
    if not path.exists():
        return "", False
    return path.read_text(encoding="utf-8", errors="replace"), True


def count_messages(text: str) -> dict[str, int]:
    lines = text.splitlines()
    return {
        "errors": sum(1 for line in lines if re.search(r"\bERROR:", line)),
        "critical_warnings": sum(1 for line in lines if re.search(r"\bCRITICAL WARNING:", line)),
        "warnings": sum(1 for line in lines if re.search(r"(?<!CRITICAL )\bWARNING:", line)),
    }


def extract_metric(text: str, name: str) -> str | None:
    patterns = [
        rf"\b{name}\s*[:=]\s*(-?\d+(?:\.\d+)?)",
        rf"\|\s*{name}\s*\|\s*(-?\d+(?:\.\d+)?)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def extract_timing_summary_metrics(text: str) -> dict[str, str | None]:
    metrics = {name: extract_metric(text, name) for name in ("WNS", "TNS", "WHS", "THS")}
    if all(value is not None for value in metrics.values()):
        return metrics

    lines = text.splitlines()
    for index, line in enumerate(lines):
        if all(token in line for token in ("WNS(ns)", "TNS(ns)", "WHS(ns)", "THS(ns)")):
            for candidate in lines[index + 1 : index + 5]:
                values = re.findall(r"-?\d+\.\d+", candidate)
                if len(values) >= 6:
                    metrics["WNS"] = values[0]
                    metrics["TNS"] = values[1]
                    metrics["WHS"] = values[4]
                    metrics["THS"] = values[5]
                    return metrics
    return metrics


def extract_utilization(text: str) -> dict[str, str]:
    summary: dict[str, str] = {}
    for label in ("Slice LUTs", "LUT as Logic", "Slice Registers", "Block RAM Tile", "DSPs"):
        pattern = rf"\|\s*{re.escape(label)}\s*\|\s*([^|]+)\|"
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            summary[label] = match.group(1).strip()
    return summary


def extract_drc(text: str) -> dict[str, str | int | None]:
    violation_lines = [line.strip() for line in text.splitlines() if re.search(r"\b(VIOLATED|Violation|CRITICAL WARNING|ERROR)\b", line, re.IGNORECASE)]
    return {
        "violation_line_count": len(violation_lines),
        "first_violation": violation_lines[0] if violation_lines else None,
    }


def summarize_report(path_text: str | None, kind: str) -> dict:
    text, exists = read_optional(path_text)
    result: dict = {
        "path": path_text,
        "status": "present" if exists else "missing",
    }
    if not exists:
        return result

    result.update(count_messages(text))
    if kind == "timing":
        result.update(extract_timing_summary_metrics(text))
        result["constraints_met"] = "All user specified timing constraints are met." in text
    elif kind == "utilization":
        result["utilization_summary"] = extract_utilization(text)
    elif kind in ("drc", "methodology"):
        result["violations"] = extract_drc(text)
    return result


def markdown(summary: dict) -> str:
    lines = ["# Vivado Report Summary", ""]
    log = summary["reports"]["log"]
    lines.append(f"- Log: {log['status']}")
    if log["status"] == "present":
        lines.append(f"- Log messages: ERROR={log['errors']}, CRITICAL WARNING={log['critical_warnings']}, WARNING={log['warnings']}")

    timing = summary["reports"]["timing"]
    lines.append(f"- Timing: {timing['status']}")
    if timing["status"] == "present":
        lines.append(f"- Timing metrics: WNS={timing.get('WNS')}, TNS={timing.get('TNS')}, WHS={timing.get('WHS')}, THS={timing.get('THS')}")

    for name in ("drc", "methodology", "utilization"):
        report = summary["reports"][name]
        lines.append(f"- {name.title()}: {report['status']}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse Vivado logs and reports into markdown and JSON summaries.")
    parser.add_argument("--log")
    parser.add_argument("--timing")
    parser.add_argument("--drc")
    parser.add_argument("--methodology")
    parser.add_argument("--utilization")
    parser.add_argument("--json-out", default="build/vivado-report-parse/summary.json")
    args = parser.parse_args()

    summary = {
        "tool": "parse_vivado_reports",
        "reports": {
            "log": summarize_report(args.log, "log"),
            "timing": summarize_report(args.timing, "timing"),
            "drc": summarize_report(args.drc, "drc"),
            "methodology": summarize_report(args.methodology, "methodology"),
            "utilization": summarize_report(args.utilization, "utilization"),
        },
    }

    root = repo_root()
    json_out = Path(args.json_out)
    if not json_out.is_absolute():
        json_out = root / json_out
    json_out.parent.mkdir(parents=True, exist_ok=True)
    json_out.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(markdown(summary))
    print(f"JSON summary: {json_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
