#!/usr/bin/env python3
"""Check that the full-reproduction command manifest is parseable and references real scripts."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "FULL_REPRODUCTION.md"
runner = ROOT / "reproduce.sh"
text = manifest.read_text(encoding="utf-8")
blocks = re.findall(r"(?ms)^\x60{3}bash[ \t]*\n(.*?)^\x60{3}[ \t]*$", text)

if len(blocks) != 1:
    raise SystemExit(f"Expected exactly one bash command block in {manifest.name}; found {len(blocks)}")

commands = 0
skipped = 0
missing = []
syntax_errors = []

for number, raw in enumerate(blocks[0].splitlines(), start=1):
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    if "<" in line:
        skipped += 1
        continue
    command = line.replace("MRBAYES=/path/to/mb ", "", 1).split("#", 1)[0].strip()
    if not command:
        continue

    check = subprocess.run(["bash", "-n", "-c", command], text=True, capture_output=True)
    if check.returncode:
        syntax_errors.append((number, check.stderr.strip()))

    for match in re.finditer(r"(?:^|\s)python3\s+([A-Za-z0-9_.-]+\.py)", command):
        script = ROOT / "src" / match.group(1)
        if not script.is_file():
            missing.append((number, script.relative_to(ROOT).as_posix()))
    commands += 1

runner_text = runner.read_text(encoding="utf-8")
if "FULL_REPRODUCTION.md" not in runner_text or "sed -n" not in runner_text:
    raise SystemExit("reproduce.sh does not parse FULL_REPRODUCTION.md")
if "^```bash$" not in runner_text or "^```$" not in runner_text:
    raise SystemExit("reproduce.sh fence patterns do not match the manifest")

if syntax_errors or missing or commands < 40:
    for number, error in syntax_errors:
        print(f"Shell syntax error on manifest line {number}: {error}", file=sys.stderr)
    for number, path in missing:
        print(f"Missing script referenced on manifest line {number}: {path}", file=sys.stderr)
    raise SystemExit(
        f"Full-reproduction manifest check failed: {commands} commands, {skipped} manual steps skipped"
    )

print(f"Full-reproduction manifest OK: {commands} commands, {skipped} manual-input steps.")
