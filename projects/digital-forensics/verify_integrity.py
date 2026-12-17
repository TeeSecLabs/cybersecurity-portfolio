#!/usr/bin/env python3
"""Create and compare SHA-256 inventories for fictional evidence files."""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

def inventory(root):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("root must be a real directory")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("symlinks are not supported in this training lab")
        if path.is_file():
            digest = hashlib.sha256()
            size = 0
            with path.open("rb") as handle:
                for block in iter(lambda: handle.read(65536), b""):
                    digest.update(block)
                    size += len(block)
            result[path.relative_to(root).as_posix()] = {"sha256":digest.hexdigest(),"bytes":size}
    return result

def compare(before, after):
    return {
        "changed": sorted(key for key in before.keys() & after.keys() if before[key] != after[key]),
        "missing": sorted(before.keys() - after.keys()),
        "added": sorted(after.keys() - before.keys()),
        "unchanged": sorted(key for key in before.keys() & after.keys() if before[key] == after[key])
    }

def demo():
    with tempfile.TemporaryDirectory(prefix="teesec-fictional-") as folder:
        root = Path(folder)
        (root/"report.txt").write_text("fictional report v1",encoding="utf-8")
        (root/"notes.txt").write_text("synthetic notes",encoding="utf-8")
        (root/"reference.txt").write_text("fictional reference",encoding="utf-8")
        before = inventory(root)
        # Changes affect only the demo-generated temporary files.
        (root/"report.txt").write_text("fictional report v2",encoding="utf-8")
        (root/"notes.txt").unlink()
        (root/"new.txt").write_text("fictional addition",encoding="utf-8")
        after = inventory(root)
        return {"before":before,"after":after,"comparison":compare(before,after)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, help="Read-only inventory of an authorized lab folder")
    args = p.parse_args()
    try:
        print(json.dumps(inventory(args.inventory) if args.inventory else demo(),indent=2))
    except (ValueError,OSError) as exc:
        p.exit(2,f"Error: {exc}\n")

if __name__ == "__main__":
    main()
