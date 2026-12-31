import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("action", choices=["record", "check"])
args = parser.parse_args()
root = Path("notes")
if not root.is_dir() or root.is_symlink():
    parser.error("Run from a folder containing a local notes directory.")
index = Path("snapshot.json")
if index.is_symlink():
    parser.error("Use a regular file for snapshot.json.")
current = {
    path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
    for path in root.rglob("*.md")
    if path.is_file() and not path.is_symlink()
}
if args.action == "record":
    if not current:
        parser.error("No Markdown files found.")
    index.write_text(json.dumps(current, indent=2, sort_keys=True), encoding="utf-8")
    print(f"Recorded {len(current)} files")
else:
    if not index.exists():
        parser.error("Record a snapshot first.")
    old = json.loads(index.read_text(encoding="utf-8"))
    changed = False
    for name in sorted(old.keys() | current.keys()):
        if old.get(name) != current.get(name):
            status = "added" if name not in old else "deleted" if name not in current else "modified"
            print(status, name)
            changed = True
    if not changed:
        print("No changes")
    raise SystemExit(int(changed))
