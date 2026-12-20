#!/usr/bin/env python3
"""Start an explain-in-html page: a copy of template.html with the figures skill's figures.css inlined.

Usage:
    python3 new_page.py <dir>/<topic>_explained.html

Refuses to overwrite an existing file. The page is self-contained: it opens offline.
The figures skill must sit next to this one (../figures/), as it does in the plugin.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent  # resolve() follows a symlinked skill folder to its real place
FIGURES_CSS = HERE.parent / 'figures' / 'figures.css'
MARKER = '/* figures.css */'


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    page = Path(sys.argv[1])
    if page.exists():
        print(f'{page} exists; not overwriting it.', file=sys.stderr)
        return 1
    template = (HERE / 'template.html').read_text(encoding='utf-8')
    if MARKER not in template:
        print(f'template.html has no {MARKER} line.', file=sys.stderr)
        return 1
    if not FIGURES_CSS.exists():
        print(f'{FIGURES_CSS} not found: the figures skill must sit next to this one.', file=sys.stderr)
        return 1
    css = FIGURES_CSS.read_text(encoding='utf-8').strip()
    page.write_text(template.replace(MARKER, css, 1), encoding='utf-8')
    print(page)
    return 0


if __name__ == '__main__':
    sys.exit(main())
