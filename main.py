#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Thursday 26 November 2026.

The broadsheet page is rendered by build_image.py (Python PIL, rendered
text and flat illustrations drawn in code) into image.png. This entry
program copies that finished page, byte for byte, to the output path,
so it is deterministic and needs no rendering libraries at run time.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
        shutil.copyfile(src, out_path)
    except OSError:
        shutil.copyfile(src, "entry.png")


if __name__ == "__main__":
    main()
