#!/usr/bin/env python3
"""Quick structural validation for the verilog-fpga-assistant skill package."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


EXPECTED_NAME = "verilog-fpga-assistant"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    frontmatter = text[4:end].strip().splitlines()
    result: dict[str, str] = {}
    for line in frontmatter:
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def collect_reference_mentions(text: str) -> list[str]:
    matches = re.findall(r"references/[A-Za-z0-9_.-]+\.md", text)
    return sorted(set(matches))


def collect_relative_md_links(text: str) -> list[str]:
    links: list[str] = []
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        clean = target.split("#", 1)[0].strip()
        if not clean or "://" in clean or clean.startswith("#"):
            continue
        if clean.endswith(".md") or "/" in clean:
            links.append(clean)
    for target in re.findall(r"`([^`]+\.md)`", text):
        if "://" not in target and not target.startswith("#"):
            links.append(target)
    return sorted(set(links))


def resolve_reference_link(reference_file: Path, link: str, root: Path, skill_dir: Path) -> Path | None:
    normalized = link.replace("\\", "/")
    if normalized.startswith("/"):
        return None
    if normalized.startswith("skill/") or normalized.startswith("examples/") or normalized.startswith("evals/"):
        return root / normalized
    if normalized.startswith("references/"):
        return skill_dir / normalized
    return reference_file.parent / normalized


def add_check(results: list[dict], ok: bool, message: str, severity: str = "error") -> None:
    results.append({"ok": ok, "severity": severity, "message": message})


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate verilog-fpga-assistant skill structure.")
    parser.add_argument("skill_dir", nargs="?", default="skill/verilog-fpga-assistant")
    args = parser.parse_args()

    root = repo_root()
    skill_dir = (root / args.skill_dir).resolve() if not Path(args.skill_dir).is_absolute() else Path(args.skill_dir).resolve()
    results: list[dict] = []

    skill_md = skill_dir / "SKILL.md"
    add_check(results, skill_md.exists(), f"SKILL.md exists at {skill_md}")

    skill_text = ""
    frontmatter: dict[str, str] = {}
    if skill_md.exists():
        skill_text = skill_md.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(skill_text)
        add_check(results, "name" in frontmatter, "SKILL.md frontmatter contains name")
        add_check(results, "description" in frontmatter, "SKILL.md frontmatter contains description")
        add_check(
            results,
            frontmatter.get("name") == EXPECTED_NAME,
            f"SKILL.md name is {EXPECTED_NAME}",
        )

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    add_check(results, openai_yaml.exists(), f"agents/openai.yaml exists at {openai_yaml}")
    if openai_yaml.exists():
        yaml_text = openai_yaml.read_text(encoding="utf-8")
        for key in ("display_name", "short_description", "default_prompt"):
            add_check(results, key in yaml_text, f"agents/openai.yaml contains {key}")

    for ref in collect_reference_mentions(skill_text):
        path = skill_dir / ref
        add_check(results, path.exists(), f"SKILL.md reference exists: {ref}")

    references_dir = skill_dir / "references"
    add_check(results, references_dir.exists(), f"references directory exists at {references_dir}")
    if references_dir.exists():
        for reference_file in sorted(references_dir.glob("*.md")):
            text = reference_file.read_text(encoding="utf-8")
            for link in collect_relative_md_links(text):
                resolved = resolve_reference_link(reference_file, link, root, skill_dir)
                if resolved is not None:
                    add_check(results, resolved.exists(), f"{reference_file.name} relative link exists: {link}")

    for readme_name in ("README.md", "README.zh-CN.md"):
        readme = root / readme_name
        add_check(results, readme.exists(), f"{readme_name} exists")
        if readme.exists():
            text = readme.read_text(encoding="utf-8").lower()
            mentions_validation = "script" in text or "validation" in text or "quick_validate" in text
            if not mentions_validation:
                message = f"{readme_name} does not mention scripts or validation commands"
                add_check(results, True, message, severity="warning")
            else:
                add_check(results, True, f"{readme_name} mentions scripts or validation commands")

    errors = [item["message"] for item in results if not item["ok"] and item["severity"] == "error"]
    warnings = [item["message"] for item in results if item["severity"] == "warning"]
    status = "PASS" if not errors else "FAIL"

    summary = {
        "tool": "quick_validate",
        "status": status,
        "skill_dir": str(skill_dir),
        "checks": results,
        "errors": errors,
        "warnings": warnings,
    }
    out_dir = root / "build" / "skill-validation"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "verilog-fpga-assistant-quick-validate.json"
    out_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"quick_validate: {status}")
    for item in results:
        prefix = "PASS" if item["ok"] else "FAIL"
        if item["severity"] == "warning":
            prefix = "WARN"
        print(f"{prefix}: {item['message']}")
    print(f"Summary: {out_path}")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
