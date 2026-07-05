#!/usr/bin/env python3
"""Probe for a local Vivado executable without requiring third-party packages."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def candidate_paths(vivado_arg: str | None) -> list[str]:
    candidates: list[str] = []
    if vivado_arg:
        candidates.append(vivado_arg)

    for key in ("VIVADO", "VIVADO_PATH"):
        value = os.environ.get(key)
        if value:
            candidates.append(value)

    for exe in ("vivado", "vivado.bat"):
        found = shutil.which(exe)
        if found:
            candidates.append(found)

    deduped: list[str] = []
    seen: set[str] = set()
    for item in candidates:
        normalized = os.path.normcase(os.path.abspath(os.path.expandvars(os.path.expanduser(item))))
        if normalized not in seen:
            seen.add(normalized)
            deduped.append(item)
    return deduped


def normalize_executable(path_text: str) -> str | None:
    path = Path(os.path.expandvars(os.path.expanduser(path_text)))
    if path.is_dir():
        names = ["vivado.bat", "vivado"] if platform.system().lower() == "windows" else ["vivado", "vivado.bat"]
        for name in names:
            child = path / name
            if child.exists():
                return str(child)
        bin_dir = path / "bin"
        for name in names:
            child = bin_dir / name
            if child.exists():
                return str(child)
        version_dirs = sorted((child for child in path.iterdir() if child.is_dir()), reverse=True)
        for version_dir in version_dirs:
            for name in names:
                child = version_dir / "bin" / name
                if child.exists():
                    return str(child)
        return None
    if path.exists():
        return str(path)
    found = shutil.which(path_text)
    if found:
        return found
    return None


def find_vivado(vivado_arg: str | None) -> tuple[str | None, list[str]]:
    attempts: list[str] = []
    for candidate in candidate_paths(vivado_arg):
        attempts.append(candidate)
        resolved = normalize_executable(candidate)
        if resolved:
            return resolved, attempts
    return None, attempts


def probe_vivado(vivado_path: str) -> tuple[int, str, str]:
    command = [vivado_path, "-version"]
    completed = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
        check=False,
    )
    output = completed.stdout or ""
    first_line = next((line.strip() for line in output.splitlines() if line.strip()), "")
    return completed.returncode, first_line, output


def has_vivado_version(version_line: str) -> bool:
    return version_line.lower().startswith("vivado ")


def write_summary(summary: dict) -> Path:
    out_dir = repo_root() / "build" / "vivado-probe"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect and run Vivado -version.")
    parser.add_argument("--vivado", help="Path to vivado or vivado.bat, or a Vivado bin directory.")
    args = parser.parse_args()

    vivado_path, attempts = find_vivado(args.vivado)
    summary = {
        "tool": "vivado_probe",
        "platform": platform.platform(),
        "vivado_path": vivado_path,
        "attempts": attempts,
        "runnable": False,
        "version_first_line": None,
        "returncode": None,
        "status": "SKIP",
    }

    if not vivado_path:
        summary["message"] = "Vivado executable not found. Set --vivado, VIVADO, VIVADO_PATH, or add vivado/vivado.bat to PATH."
        out_path = write_summary(summary)
        print("SKIP: Vivado executable not found.")
        print("Set --vivado, VIVADO, VIVADO_PATH, or add vivado/vivado.bat to PATH.")
        print(f"Summary: {out_path}")
        return 2

    try:
        returncode, version_line, output = probe_vivado(vivado_path)
    except OSError as exc:
        summary["message"] = f"Vivado could not be executed: {exc}"
        out_path = write_summary(summary)
        print(f"FAIL: Vivado could not be executed: {exc}")
        print(f"Vivado path: {vivado_path}")
        print(f"Summary: {out_path}")
        return 2

    summary["returncode"] = returncode
    summary["version_first_line"] = version_line
    summary["runnable"] = returncode == 0 or has_vivado_version(version_line)
    summary["status"] = "PASS" if summary["runnable"] else "FAIL"
    summary["raw_output"] = output
    out_path = write_summary(summary)

    print(f"Vivado path: {vivado_path}")
    print(f"Version: {version_line or '<no version line>'}")
    print(f"Platform: {summary['platform']}")
    print(f"Runnable: {summary['runnable']}")
    print(f"Summary: {out_path}")
    return 0 if summary["runnable"] else 1


if __name__ == "__main__":
    sys.exit(main())
