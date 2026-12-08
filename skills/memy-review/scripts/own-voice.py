#!/usr/bin/env python3
"""Turn the shop owner's own recording into reelcrew voice takes for a farm-market project.

Usage:
  python3 own-voice.py <project-dir> --audio <audio.m4a> --map <scene-map.json> [--speed 1.3] [--title "..."]

The words come from `reelcrew transcribe` (<project>/transcript/<audio-stem>.words.json,
{"words": [{"text", "start_ms", "end_ms"}]}). The map names which word indexes make each
line of each scene, fixes words the transcriber heard wrong, and cuts the tail:

  {"end": 67.85,                                  # seconds; drop anything after (transcriber hallucinations)
   "fix": {"11": "soi", "47": "Johnson's"},       # word index -> corrected text (shown in captions)
   "scenes": [{"id": "s01-hook", "lines": [[0, 20], [21, 39]]},
              {"id": "s07-offer", "lines": [[214, 231]], "outro": true}]}

Lines in one scene must be contiguous (a scene is one continuous audio cut). Put a retake
the owner said twice between two scenes and leave its words out of every range.

Writes audio/vo/takes/<scene>.wav (sped up with atempo, timings divided by the speed),
audio/vo/takes/scenes.json (timing "heard"), story.json script.scenes, title and voice.
The storyboard and cues are left alone. Idempotent for the same inputs.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

PAD_IN, PAD_OUT = 0.06, 0.18


def cap(t: str) -> str:
    return t[:1].upper() + t[1:]


def build(project: Path, audio: Path, smap: dict, speed: float) -> tuple[dict, list]:
    words_file = project / "transcript" / f"{audio.stem}.words.json"
    if not words_file.exists():
        raise SystemExit(f"missing {words_file}: run reelcrew transcribe <audio> --out-dir {project}/transcript --lang vi first")
    W = json.loads(words_file.read_text(encoding="utf-8"))["words"]
    toks = [w["text"] for w in W]
    for k, v in smap.get("fix", {}).items():
        toks[int(k)] = v
    end_cap = float(smap.get("end", W[-1]["end_ms"] / 1000 + PAD_OUT))
    takes = project / "audio" / "vo" / "takes"
    takes.mkdir(parents=True, exist_ok=True)
    out, script = {}, []
    for sc in smap["scenes"]:
        sid, lines = sc["id"], sc["lines"]
        for (_, j), (i2, _) in zip(lines, lines[1:]):
            if i2 != j + 1:
                raise SystemExit(f"{sid}: lines must be contiguous (gap after word {j}); move the retake between scenes")
        a = max(0.0, W[lines[0][0]]["start_ms"] / 1000 - PAD_IN)
        b = min(W[lines[-1][1]]["end_ms"] / 1000 + PAD_OUT, end_cap)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", str(audio),
                        "-af", f"atempo={speed}", "-ar", "48000", "-ac", "1", str(takes / f"{sid}.wav")], check=True)
        L, S = [], []
        for n, (i, j) in enumerate(lines, 1):
            ws = [{"t": toks[k], "s": round((W[k]["start_ms"] / 1000 - a) / speed, 3),
                   "e": round((W[k]["end_ms"] / 1000 - a) / speed, 3)} for k in range(i, j + 1)]
            ws[0]["t"] = cap(ws[0]["t"])
            text = cap(" ".join(toks[i:j + 1]))
            L.append({"id": f"{sid}.{n}", "text": text, "start": ws[0]["s"], "end": ws[-1]["e"], "words": ws})
            S.append({"text": text})
        out[sid] = {"file": f"{sid}.wav", "duration": round((b - a) / speed, 3), "timing": "heard", "lines": L}
        entry = {"id": sid, "lines": S}
        if sc.get("outro"):
            entry["outro"] = True
        script.append(entry)
    (takes / "scenes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out, script


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--map", type=Path, required=True)
    ap.add_argument("--speed", type=float, default=1.3)
    ap.add_argument("--title")
    a = ap.parse_args()
    project = a.project.expanduser()
    smap = json.loads(a.map.read_text(encoding="utf-8"))
    out, script = build(project, a.audio.expanduser(), smap, a.speed)
    sp = project / "story.json"
    story = json.loads(sp.read_text(encoding="utf-8"))
    story.setdefault("script", {})["scenes"] = script
    if a.title:
        story["script"]["title"] = a.title
    story["voice"] = {"engine": "own-recording", "voice": "chủ shop", "tempo": 1.0,
                      "source": str(a.audio), "speed": a.speed}
    sp.write_text(json.dumps(story, ensure_ascii=False, indent=2), encoding="utf-8")
    total = sum(s["duration"] for s in out.values())
    for s in out.values():
        for line in s["lines"]:
            print(f'{line["id"]:<18} {line["end"] - line["start"]:4.1f}s  {line["text"]}')
    print(f"voice total {total:.1f}s at x{a.speed}; set timeline.duration ≈ total + scene gaps (check music.py)")


if __name__ == "__main__":
    sys.exit(main())
