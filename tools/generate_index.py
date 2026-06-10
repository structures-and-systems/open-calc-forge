"""
tools/generate_index.py

Walks the functions/ directory, reads every metadata.json, and writes
index.json at the repo root.

Usage:
    python tools/generate_index.py [--output <path>]

The output path defaults to index.json in the repo root.
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
FUNCTIONS_DIR = REPO_ROOT / "functions"
DEFAULT_OUTPUT = REPO_ROOT / "index.json"

# Folders that are not language implementations (sit alongside metadata.json)
NON_LANGUAGE_DIRS = {"tests", "bin", "obj"}


def discover_languages(calc_dir: Path) -> list[str]:
    return sorted(
        d.name
        for d in calc_dir.iterdir()
        if d.is_dir() and d.name not in NON_LANGUAGE_DIRS
    )


def build_entry(metadata_path: Path) -> dict:
    calc_dir = metadata_path.parent

    with metadata_path.open(encoding="utf-8") as f:
        meta = json.load(f)

    rel_path = calc_dir.relative_to(REPO_ROOT).as_posix()

    return {
        "path": rel_path,
        "member": meta.get("member", calc_dir.parent.parent.name),
        "configuration": meta.get("configuration", calc_dir.parent.name),
        "id": meta["id"],
        "version": meta["version"],
        "status": meta["status"],
        "description": meta.get("description", ""),
        "domains": meta.get("domains", []),
        "related": meta.get("related", []),
        "languages": discover_languages(calc_dir),
        "references": meta.get("references", []),
    }


def generate(output_path: Path) -> None:
    if not FUNCTIONS_DIR.exists():
        print(
            f"ERROR: functions directory not found at {FUNCTIONS_DIR}", file=sys.stderr)
        sys.exit(1)

    entries = []
    for metadata_path in sorted(FUNCTIONS_DIR.rglob("metadata.json")):
        try:
            entries.append(build_entry(metadata_path))
        except (KeyError, json.JSONDecodeError) as e:
            print(f"WARNING: skipping {metadata_path} — {e}", file=sys.stderr)

    index = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "functions": entries,
    }

    output_path.write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"index written to {output_path} ({len(entries)} function(s))")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate index.json for OpenCalcForge.")
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT,
        help="Output path for index.json (default: repo root)"
    )
    args = parser.parse_args()
    generate(args.output)


if __name__ == "__main__":
    main()
