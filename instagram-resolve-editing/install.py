#!/usr/bin/env python3
"""Install the local skill without downloading dependencies or modifying Resolve."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

NAME = "instagram-resolve-editing"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=Path.home()/".agents"/"skills", help="Skill discovery directory for your agent")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    parent = args.skills_dir.expanduser().resolve()
    target = parent / NAME
    if target.exists() or target.is_symlink():
        parser.error("Destination already exists; refusing to overwrite: " + str(target))
    for name in ("SKILL.md", "references", "scripts"):
        if not (source/name).exists():
            parser.error("Missing package component: " + name)
    files = [source/"SKILL.md", *sorted((source/"references").rglob("*")), *sorted((source/"scripts").rglob("*"))]
    if any(f.is_symlink() for f in files):
        parser.error("Package contains a symbolic link")
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".skill-stage-", dir=parent) as tmp:
        stage = Path(tmp)/NAME
        stage.mkdir()
        for f in files:
            if f.is_file():
                dest = stage/f.relative_to(source)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, dest)
        # Reserve destination exclusively; never replace an existing installation.
        target.mkdir()
        try:
            for f in stage.iterdir():
                shutil.move(str(f), str(target/f.name))
        except BaseException:
            shutil.rmtree(target)
            raise
    print("Installed:", target)
    print("Restart your agent and verify skill discovery. Resolve integration is separate.")

if __name__ == "__main__":
    main()
