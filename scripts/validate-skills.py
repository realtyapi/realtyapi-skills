#!/usr/bin/env python3
"""Validate the SKILL.md files in this repo.

Checks every skills/<name>/SKILL.md for:
  - presence of a YAML frontmatter block (--- ... ---)
  - required fields: name, description
  - name matches the containing directory
  - name is lowercase letters, digits and hyphens, at most 64 characters
  - description is specific (40+ characters) and at most 1024 characters
  - no duplicate skill names
  - files the skill points to (scripts/..., ../<skill>/...) exist

Exits non-zero if any check fails. No third-party dependencies required.
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")

REQUIRED_FIELDS = ("name", "description")
MIN_DESCRIPTION_LEN = 40
MAX_DESCRIPTION_LEN = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"(?<![\w/.])((?:\.\./[\w-]+/)?(?:scripts|references)/[\w./-]+\.(?:py|md))")


def parse_frontmatter(text: str):
    """Return the raw frontmatter block (between the first two '---' lines)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out = []
    for line in lines[1:]:
        if line.strip() == "---":
            return "\n".join(out)
        out.append(line)
    return None


def top_level_value(frontmatter: str, key: str):
    """Get a top-level scalar value for `key` (handles inline and YAML block scalars)."""
    lines = frontmatter.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(key + ":"):
            rest = line[len(key) + 1:].strip()
            if rest and rest not in (">-", "|", ">", "|-", ">+"):
                return rest.strip().strip("'\"")
            # block scalar: collect indented continuation lines
            block = []
            for cont in lines[i + 1:]:
                if cont and not cont[0].isspace():
                    break
                block.append(cont.strip())
            return " ".join(b for b in block if b).strip()
    return None


def main() -> int:
    if not os.path.isdir(SKILLS_DIR):
        print(f"ERROR: no skills/ directory at {SKILLS_DIR}")
        return 1

    errors: list[str] = []
    seen_names: dict[str, str] = {}
    count = 0

    for name in sorted(os.listdir(SKILLS_DIR)):
        skill_dir = os.path.join(SKILLS_DIR, name)
        if not os.path.isdir(skill_dir):
            continue
        path = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(path):
            errors.append(f"{name}: missing SKILL.md")
            continue

        count += 1
        with open(path, encoding="utf-8") as fh:
            text = fh.read()

        fm = parse_frontmatter(text)
        if fm is None:
            errors.append(f"{name}: missing or malformed YAML frontmatter")
            continue

        for field in REQUIRED_FIELDS:
            if top_level_value(fm, field) is None:
                errors.append(f"{name}: frontmatter missing required field '{field}'")

        fm_name = top_level_value(fm, "name")
        if fm_name and fm_name != name:
            errors.append(f"{name}: frontmatter name '{fm_name}' != directory '{name}'")
        if fm_name:
            if fm_name in seen_names:
                errors.append(f"{name}: duplicate skill name '{fm_name}'")
            seen_names[fm_name] = name

        if fm_name and (len(fm_name) > 64 or not NAME_RE.match(fm_name)):
            errors.append(f"{name}: name must be lowercase-hyphenated and at most 64 characters")

        desc = top_level_value(fm, "description")
        if desc is not None and len(desc) < MIN_DESCRIPTION_LEN:
            errors.append(
                f"{name}: description too short ({len(desc)} chars); be more specific"
            )
        if desc is not None and len(desc) > MAX_DESCRIPTION_LEN:
            errors.append(f"{name}: description too long ({len(desc)} chars, max {MAX_DESCRIPTION_LEN})")

        for ref in sorted(set(PATH_RE.findall(text))):
            if "<" in ref or "{" in ref:
                continue
            target = os.path.normpath(os.path.join(skill_dir, ref))
            if not os.path.exists(target):
                errors.append(f"{name}: points to {ref}, which does not exist")

    if errors:
        print(f"FAILED — {len(errors)} problem(s) across {count} skill(s):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK — {count} skill(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
