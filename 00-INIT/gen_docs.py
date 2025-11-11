#!/usr/bin/env python3
import os
from pathlib import Path

ROOT = Path(".")
for folder in sorted(ROOT.iterdir()):
    if folder.is_dir() and folder.name.startswith(tuple("0123456789")):
        index = folder / "README.md"
        if not index.exists():
            # Create folder README with timestamp
            timestamp = os.popen('date "+%Y-%m-%d %H:%M:%S %Z"').read().strip()
            index.write_text(f"# {folder.name} – {folder.name[4:].replace('-', ' ')}\n\n*Auto-generated: {timestamp}*\n\n")
        # Add to MkDocs nav
        print(f"  - \"{folder.name}\": {folder.name}/")
