#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Render a local HTML page or SVG file in dark and in light, and cut the screenshots into readable parts.

Usage:
    python3 render_check.py <page.html> [--theme both|dark|light] [--width 960] [--part-height 1100]
                            [--browser PATH]

Prints the folder holding, for each theme, dark_full.png and dark_part00.png, dark_part01.png, ...
Read the dark parts first, then the light ones; fix any label that overlaps, is clipped, is truncated
or is too faint, and run it again. Each run writes to a new temporary folder, so nothing ever has to
be deleted.

The theme is the system setting that the page sees (prefers-color-scheme). A page whose switch forces
Dark or Light, or that has a single palette, looks the same in both: it is cut once, and a note says so.

Needs the Python package Pillow (pip install pillow, or run the script with `uv run`, which
installs it from the block above) and Chrome, Chromium or Edge.
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    from PIL import Image, ImageChops
except ImportError:
    sys.exit('render_check.py needs Pillow: pip install pillow (or run it with: uv run render_check.py ...)')

# Looked up on PATH first, then at the usual install locations on macOS and Windows.
BROWSER_NAMES = ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome',
                 'microsoft-edge', 'msedge')
BROWSER_PATHS = (
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
)

# The values of Chrome's preferredColorScheme setting, in the order in which the themes are shown.
THEMES = {'dark': 0, 'light': 1}


def find_browser() -> str | None:
    for name in BROWSER_NAMES:
        found = shutil.which(name)
        if found:
            return found
    return next((path for path in BROWSER_PATHS if Path(path).exists()), None)


def screenshot(browser: str, page: Path, out: Path, theme: str, width: int, height: int) -> None:
    subprocess.run([
        browser, '--headless=new', '--disable-gpu', '--hide-scrollbars',
        f'--window-size={width},{height}', f'--screenshot={out}',
        f'--blink-settings=preferredColorScheme={THEMES[theme]}',
        page.resolve().as_uri()
    ],
                   check=True,
                   capture_output=True,
                   timeout=120)


def content_bottom(image: Image.Image) -> int:
    """The last row that differs from the page background (taken from the bottom-right pixel)."""
    background = Image.new('RGB', image.size, image.getpixel((image.width - 1, image.height - 1)))
    box = ImageChops.difference(image, background).getbbox()
    return box[3] if box else image.height


def render(browser: str, page: Path, out: Path, theme: str, width: int) -> Image.Image:
    """The whole page in one theme, cut just below its last row. The uncut screenshot stays in out."""
    height = 20000
    while True:
        screenshot(browser, page, out, theme, width, height)
        image = Image.open(out).convert('RGB')
        bottom = content_bottom(image)
        # Content reaching the bottom edge means the window was too short for the page.
        if bottom < height - 40 or height >= 80000:
            return image.crop((0, 0, image.width, min(bottom + 20, image.height)))
        height *= 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('page', type=Path)
    parser.add_argument('--theme', choices=('both', *THEMES), default='both')
    parser.add_argument('--width', type=int, default=960)
    parser.add_argument('--part-height', type=int, default=1100)
    parser.add_argument('--browser', help='path to Chrome, Chromium or Edge, if it is not found by itself')
    args = parser.parse_args()

    if not args.page.exists():
        print(f'{args.page} not found.', file=sys.stderr)
        return 1
    if args.browser and not (shutil.which(args.browser) or Path(args.browser).exists()):
        print(f'{args.browser} not found: give the full path to Chrome, Chromium or Edge.', file=sys.stderr)
        return 1
    browser = args.browser or find_browser()
    if browser is None:
        print('No Chrome, Chromium or Edge found (tried ' + ', '.join(BROWSER_NAMES) +
              ' on PATH, and the usual install folders). Pass its path with --browser.', file=sys.stderr)
        return 1

    out_dir = Path(tempfile.mkdtemp(prefix='render_check_'))
    themes = list(THEMES) if args.theme == 'both' else [args.theme]
    with ThreadPoolExecutor() as pool:  # one browser per theme, at the same time
        images = dict(zip(themes, pool.map(
            lambda theme: render(browser, args.page, out_dir / f'{theme}_full.png', theme, args.width), themes)))

    print(out_dir)
    if len(images) == 2 and images['dark'].tobytes() == images['light'].tobytes():
        print('note: the page looks the same in both themes (its switch forces one, or it has a single palette), '
              'so only one set of parts was cut')
        del images['light']
    for theme, image in images.items():
        tops = range(0, image.height, args.part_height)
        for index, top in enumerate(tops):
            part = image.crop((0, top, image.width, min(top + args.part_height, image.height)))
            part.save(out_dir / f'{theme}_part{index:02d}.png')
        print(f'{theme}: {len(tops)} parts, {theme}_part00.png to {theme}_part{len(tops) - 1:02d}.png, '
              f'page height {image.height}px')
    return 0


if __name__ == '__main__':
    sys.exit(main())
