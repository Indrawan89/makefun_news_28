#!/usr/bin/env python3
"""THE WORLD TODAY - Saturday 28 November 2026.

A make.fun news-image entry. The poster (entry.png, 1024x1024) is drawn
at build time by render.py and shipped in this repository; this program
simply copies it to the output directory, which is the layout the kit's
RULES.txt blesses as the simplest entry: a repository holding the image
and a one-line program that copies it there.

The image sums up the world's news of Saturday 28 November 2026: a
school blast in Kunar, Afghanistan; a record drone night over Ukraine;
Taiwan's local elections; a landslide in Victoria, Australia; a cult
verdict in Kenya; Germany's record budget; Black Friday sales in the
United States; a helicopter crash in Peru; and a migrant boat off the
Canary Islands. Every story was first reported on 28 November 2026.

Standard library only, no network, no clock, no randomness. Running it
twice writes byte-identical output.

Usage:  python3 main.py
        MAKEFUN_OUTPUT_DIR=/output python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit("entry.png over the 1 MiB gate: %d bytes" % size)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    main()
