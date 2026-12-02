import json
from pathlib import Path

ignored = {".git", ".venv", "__pycache__"}
files = []

for path in Path(".").rglob("*.md"):
    if any(part in ignored for part in path.parts):
        continue
    files.append(path.as_posix().removeprefix("./"))

files.sort(key=str.casefold)

Path("content-index.json").write_text(
    json.dumps(files, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print(f"Wrote {len(files)} Markdown paths to content-index.json")
