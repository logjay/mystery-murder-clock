import json
from pathlib import Path

ignored_directories = {
    ".git",
    ".venv",
    "__pycache__",
}

files = []

for path in Path(".").rglob("*.md"):
    if any(part in ignored_directories for part in path.parts):
        continue

    files.append(path.as_posix().removeprefix("./"))

# This exact order defines the bit positions in every selection code.
files.sort(key=lambda path: (path.casefold(), path))

if len(files) > 128:
    raise SystemExit(
        f"Found {len(files)} Markdown files; this app supports up to 128."
    )

Path("content-index.json").write_text(
    json.dumps(files, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print(f"Wrote {len(files)} Markdown paths to content-index.json")
