#!/usr/bin/env python3
"""List clients and projects in the Obsidian project vault as TSV.

  projects.py               find the vault, print every client and project
  projects.py --vault PATH  use this vault
  projects.py --where       print only the vault path

The vault is the one Obsidian knows about that contains Projects.base. Columns:
type, client, name, status, due, parent, path (relative to the vault).
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

OBSIDIAN_CONFIG = Path.home() / "Library/Application Support/obsidian/obsidian.json"
FIELDS = ("type", "client", "status", "due", "parent")


def find_vault() -> Path:
    try:
        vaults = json.loads(OBSIDIAN_CONFIG.read_text())["vaults"].values()
    except (OSError, KeyError, ValueError) as e:
        sys.exit(f"cannot read {OBSIDIAN_CONFIG}: {e}; pass --vault")
    found = [Path(v["path"]) for v in vaults if (Path(v["path"]) / "Projects.base").is_file()]
    if len(found) != 1:
        sys.exit(f"expected one vault with Projects.base, found {[str(p) for p in found]}; pass --vault")
    return found[0]


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip() in FIELDS:
            out[key.strip()] = re.sub(r'^"?\[\[(.*?)\]\]"?$', r"\1", value.strip())
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", type=Path)
    ap.add_argument("--where", action="store_true")
    args = ap.parse_args()

    vault = args.vault or find_vault()
    if args.where:
        print(vault)
        return

    rows = []
    for root, dirs, files in os.walk(vault / "Clients"):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            if not name.endswith(".md"):
                continue
            path = Path(root) / name
            fm = frontmatter(path)
            if fm.get("type") not in ("client", "project"):
                continue
            client = fm.get("client") or (path.stem if fm["type"] == "client" else "")
            rows.append((fm["type"], client, path.stem, fm.get("status", ""), fm.get("due", ""),
                         fm.get("parent", ""), str(path.relative_to(vault))))

    print("type\tclient\tname\tstatus\tdue\tparent\tpath")
    for row in sorted(rows, key=lambda r: (r[1], r[0], r[2])):
        print("\t".join(row))


if __name__ == "__main__":
    main()
