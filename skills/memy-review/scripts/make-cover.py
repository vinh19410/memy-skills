#!/usr/bin/env python3
"""Make the 1080x1920 TikTok cover of a memy-review project.

Usage:
  python3 make-cover.py <project> --line1 "Sữa dưỡng" --line2 "Johnson's" \
      --sub "Dịu nhẹ cho da bé sơ sinh" [--bg assets/media/01-basket-full.jpg] \
      [--pos 38%] [--scale 1.08] [--html-only]

Writes <project>/video/cover.html from assets/cover.html (white title line,
yellow product line, one sub line, the pink "Mẹ Mỹ Soi Kỹ" pill), renders it
with `reelcrew render` and saves <project>/renders/cover/cover.jpg.
--bg is relative to <project>/video. --pos moves the photo sideways so the
product sits under the text; --scale > 1 pushes the photo down from the top.
Text is HTML-escaped. Keep line1/line2 at most ~12 letters each.
"""
import argparse
import html
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent


def build_html(bg: str, line1: str, line2: str, sub: str, pos: str, scale: float) -> str:
    page = (SKILL / "assets" / "cover.html").read_text(encoding="utf-8")
    values = {
        "BG": html.escape(bg, quote=True),
        "LINE1": html.escape(line1),
        "LINE2": html.escape(line2),
        "SUB": html.escape(sub),
        "POS": html.escape(pos),
        "SCALE": f"{scale:g}",
    }
    for key, val in values.items():
        page = page.replace("{{" + key + "}}", val)
    return page


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--line1", required=True, help="white title line, e.g. product type")
    ap.add_argument("--line2", required=True, help="yellow title line, e.g. brand")
    ap.add_argument("--sub", required=True, help="one benefit line from data/facts.md")
    ap.add_argument("--bg", default="assets/media/01-basket-full.jpg")
    ap.add_argument("--pos", default="38%")
    ap.add_argument("--scale", type=float, default=1.08)
    ap.add_argument("--html-only", action="store_true")
    a = ap.parse_args()

    video = a.project.expanduser() / "video"
    if not (video / a.bg).exists():
        sys.exit(f"missing background {video / a.bg}")
    (video / "cover.html").write_text(build_html(a.bg, a.line1, a.line2, a.sub, a.pos, a.scale), encoding="utf-8")
    if a.html_only:
        print(video / "cover.html")
        return 0

    out_dir = video.parent / "renders" / "cover"
    subprocess.run(["reelcrew", "render", "cover.html", "--stills", "0", "--duration", "1",
                    "--size", "1080x1920", "--out-dir", str(out_dir), "--no-sheet"],
                   cwd=video, check=True)
    still = out_dir / "still-0000.00s.jpg"
    cover = out_dir / "cover.jpg"
    shutil.copyfile(still, cover)
    print(cover)
    return 0


if __name__ == "__main__":
    sys.exit(main())
