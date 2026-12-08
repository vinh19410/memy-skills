#!/usr/bin/env python3
"""Apply the Mẹ Mỹ Soi Kỹ review settings to a reelcrew farm-market project.

Usage: python3 apply-memy.py <project-dir> [--duration 52]

Idempotent. Run after story.json has its storyboard and cues, and again after any rewrite
of them. It:
  - patches video/scenes/farm-scenes.js so a scene picture can be a muted .mp4 clip
    (seeked frame-accurately by page.js) and so howto/tips accept "fullBleed": true
    (photo or clip full frame instead of a small card or polaroid);
  - appends assets/fresh-overrides.css to video/styles/fresh.css once (photos full frame,
    shade for legibility, notes/tag lifted clear of the captions);
  - sets timeline.duration;
  - raises page/stamp cues to vol 0.9, gain "in_band" (they sank under the music).
The voice is not touched: own-voice.py sets it.
"""
import argparse
import json
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
MARKER = "/* memy-review: photos full frame"
JS_MARKER = "function picture(parent, src, cls, t0, t1, from = 0)"
LOUD_CUES = {"page", "stamp"}

PICTURE = '''  /** A full-frame picture: an <img>, or a muted <video> (an .mp4 src) seeked by page.js inside [t0 - lead, t1 + tail]. */
  function picture(parent, src, cls, t0, t1, from = 0) {
    if (!/\\.mp4$/i.test(src)) { const img = h("img", cls, null, parent); img.src = src; return img; }
    const v = h("video", cls, null, parent);
    const lead = Math.min(0.8, from);
    v.muted = true; v.setAttribute("muted", ""); v.setAttribute("playsinline", ""); v.preload = "auto";
    v.dataset.start = String(Math.max(0, t0 - lead)); v.dataset.duration = String(t1 + 1.0 - Math.max(0, t0 - lead));
    v.dataset.mediaStart = String(from - lead); v.src = src;
    return v;
  }

'''

# (anchor in the upstream farm-scenes.js, replacement). Each anchor must occur exactly once.
JS_EDITS = [
    ('  /** Full-frame background photo (used when a scene has "bg")',
     PICTURE + '  /** Full-frame background photo (used when a scene has "bg")'),
    ('    const bg = h("img", "bg", null, el);\n    bg.src = src;\n',
     '    const bg = picture(el, src, "bg", ctx.start, ctx.end, 0.8);\n'),
    ('      const img = h("img", i ? "bg rv" : "bg", null, frame);\n      img.src = p.src;\n'
     '      const t0 = i ? ctx.at(p.at, ctx.start + 2) : ctx.start;\n',
     '      const t0 = i ? ctx.at(p.at, ctx.start + 2) : ctx.start;\n'
     '      const img = picture(frame, p.src, i ? "bg rv" : "bg", t0, ctx.end, p.from ?? 0.8);\n'),
    ('    header(el, { title: s.title }, { ...ctx, featureNo: 0 });\n    const art = h("img", "howto-art rv", null, el);\n'
     '    art.src = s.src;\n    kit.pop(art, ctx.start + 0.3, { from: 0.8, d: 0.6, ease: "back.out(1.4)" });\n',
     '    if (s.fullBleed) { background(el, ctx, s.src, { pan: s.pan || "in" }); h("div", "shade top", null, el); }\n'
     '    header(el, { title: s.title }, { ...ctx, featureNo: 0 });\n    if (!s.fullBleed) {\n'
     '      const art = h("img", "howto-art rv", null, el);\n      art.src = s.src;\n'
     '      kit.pop(art, ctx.start + 0.3, { from: 0.8, d: 0.6, ease: "back.out(1.4)" });\n    }\n'),
    ('    header(el, { title: s.title }, { ...ctx, featureNo: 0 });\n    window.IK.cards.checklist(',
     '    if (s.fullBleed && s.photo) { background(el, ctx, s.photo, { pan: s.pan || "in" }); h("div", "shade top", null, el); }\n'
     '    header(el, { title: s.title }, { ...ctx, featureNo: 0 });\n    window.IK.cards.checklist('),
    ('    if (s.photo) {\n      const pol = h("div", "polaroid rv"',
     '    if (s.photo && !s.fullBleed) {\n      const pol = h("div", "polaroid rv"'),
]


def patch_js(js: Path) -> bool:
    text = js.read_text(encoding="utf-8")
    if JS_MARKER in text:
        return False
    for old, new in JS_EDITS:
        n = text.count(old)
        if n != 1:
            raise SystemExit(f"{js}: anchor found {n} times, upstream farm-scenes.js changed; patch by hand:\n{old}")
        text = text.replace(old, new)
    js.write_text(text, encoding="utf-8")
    return True


def apply(project: Path, duration: float) -> list[str]:
    done = []
    css = project / "video" / "styles" / "fresh.css"
    js = project / "video" / "scenes" / "farm-scenes.js"
    for f in (css, js):
        if not f.exists():
            raise SystemExit(f"missing {f}: init the project with --look farm-market --style fresh first")
    if patch_js(js):
        done.append("farm-scenes.js: mp4 clips + fullBleed")
    text = css.read_text(encoding="utf-8")
    if MARKER not in text:
        css.write_text(text + (SKILL / "assets" / "fresh-overrides.css").read_text(encoding="utf-8"), encoding="utf-8")
        done.append("fresh.css: photos full frame")

    story_path = project / "story.json"
    story = json.loads(story_path.read_text(encoding="utf-8"))
    tl = story.setdefault("timeline", {})
    if tl.get("duration") != duration:
        tl["duration"] = duration
        done.append(f"timeline.duration: {duration}")
    n = 0
    for cue in story.get("cues", []):
        if cue.get("sfx") in LOUD_CUES and (cue.get("vol") != 0.9 or cue.get("gain") != "in_band"):
            cue["vol"] = 0.9
            cue["gain"] = "in_band"
            n += 1
    if n:
        done.append(f"cues: {n} page/stamp raised")
    story_path.write_text(json.dumps(story, ensure_ascii=False, indent=2), encoding="utf-8")
    return done


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--duration", type=float, default=52)
    a = ap.parse_args()
    done = apply(a.project.expanduser(), a.duration)
    print("\n".join(done) if done else "already applied")


if __name__ == "__main__":
    sys.exit(main())
