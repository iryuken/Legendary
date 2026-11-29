#!/usr/bin/env python3
"""Generate docs/switches.md from the Rust sources.

Every VICTORY_* name the crates read, with the file, line and code context
that reads it, plus the nearest doc comment above when it mentions a switch.
Run from the repo root: python3 tools/docs-switches.py
"""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"VICTORY_[A-Z0-9_]+")

rows = {}
for path in sorted(ROOT.glob("crates/**/*.rs")) + sorted(ROOT.glob("apps/**/*.rs")):
    text = path.read_text(errors="ignore").splitlines()
    for i, line in enumerate(text):
        for name in NAME.findall(line):
            if name in rows:
                continue
            if not re.search(r"env::var|var_os|switch::on|ab::pick|ab::bit|asked_for!|env_mb|env::var_os", line):
                continue
            # nearest contiguous doc comment above
            doc = []
            j = i - 1
            while j >= 0 and text[j].lstrip().startswith(("///", "//!", "//")):
                doc.append(text[j].lstrip().lstrip("/").strip())
                j -= 1
            doc = " ".join(reversed([d for d in doc if d]))
            if name not in doc and "switch" not in doc.lower():
                doc = ""
            ctx = line.strip()
            rows[name] = (str(path.relative_to(ROOT)), i + 1, doc, ctx)

out = [
    "# Switches",
    "",
    "Generated from the Rust sources by `tools/docs-switches.py`; do not edit by",
    "hand. Every `VICTORY_*` name the layer reads is listed here, with the file",
    "and line that reads it. Defaults are the expression at that line: a switch",
    "written `=1` is off unless set, one written `is_none_or(|v| v != \"0\")` is on",
    "unless set to 0.",
    "",
    "| switch | read in | what the code says |",
    "|---|---|---|",
]
for name in sorted(rows):
    path, line, doc, ctx = rows[name]
    what = doc[:220].replace("|", "\\|") if doc else "`" + ctx[:160].replace("|", "\\|") + "`"
    out.append(f"| `{name}` | `{path}:{line}` | {what} |")
out.append("")
out.append(f"{len(rows)} switches.")
(ROOT / "docs/switches.md").write_text("\n".join(out) + "\n")
print(f"docs/switches.md: {len(rows)} switches")
