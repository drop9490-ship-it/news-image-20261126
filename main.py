#!/usr/bin/env python3
"""Salin halaman depan yang sudah di-render ke direktori output.

Server hanya menjalankan file ini (Python 3, standard library saja).
File entry.png yang berada di samping main.py disalin ke
<output>/entry.png, dengan <output> dari $MAKEFUN_OUTPUT_DIR
(default /output). Tanpa rendering, tanpa network, tanpa jam,
tanpa acak: byte yang ditulis sama di setiap run.
"""

import os
import shutil
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png missing next to main.py")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
