#!/usr/bin/env python3
"""Tự soát bản nháp CapCut trước khi đưa người dùng duyệt (bước "tự review" của memy-editor).

Đọc draft_info.json của bản nháp (không ghi gì vào bản nháp) và:
  1. CHỮ ĐÈ NHAU: mọi lớp ảnh chữ/icon/thẻ (PNG trong work/text/…) hiện cùng lúc mà khung chữ thật
     (vùng không trong suốt) giao nhau; chữ ra ngoài khung, vào dải nút TikTok (dưới 20 %, cột phải).
  2. HÌNH – LỜI: mỗi cảnh ở track chính kèm chữ được nói trong cảnh đó (voice_map.json), mỗi lớp chữ kèm
     chữ đang nói lúc nó hiện; ghép ảnh soát `sync_XX.jpg` lấy khung giữa cảnh từ preview_draft.mp4.
  3. ÂM THANH: SFX không rơi vào lúc nào có chữ/cảnh mới, clip gốc còn tiếng, voice hết sớm/muộn so với hình,
     cảnh ngắn < 2 s hoặc dài > 7 s.

    uv run --with pillow python review-draft.py <thư_mục_bản_nháp> --work <đích>/work [--preview work/preview_draft.mp4]

Kết quả: <work>/review/report.json + report.txt + sync_XX.jpg. Thoát mã 1 khi còn lỗi (ERROR).
Lỗi chữ/âm thanh là kết luận chắc; khớp hình – lời thì agent phải XEM ảnh sync_XX.jpg mới kết luận được.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

US = 1e6
SAFE_BOTTOM = 0.80      # dải dưới 20 % là caption/nút TikTok
SAFE_RIGHT = 0.88       # cột phải: tim, bình luận
NOTE_Y_MIN = 1800       # dòng lưu ý "*Chia sẻ cá nhân…" được phép ở đáy (rule mục 8, clip review)
OVERLAP_PX = 6          # chạm nhau dưới mức này (bóng mờ) không tính là đè
SFX_NEAR = 0.25         # SFX phải gần một mốc chữ/cảnh trong ± giây này
EXCLUDE = ("shade_top", "sticker", "cover")


def seg_time(s: dict) -> tuple[float, float]:
    t = s["target_timerange"]
    return t["start"] / US, (t["start"] + t["duration"]) / US


def overlay_layers(d: dict, W: int, H: int, alpha_box) -> list[dict]:
    """Các lớp ảnh chữ/icon (track video thứ 2 trở đi, PNG nhỏ hơn cả khung)."""
    vids = {m["id"]: m for m in d["materials"]["videos"]}
    video_tracks = [t for t in d["tracks"] if t["type"] == "video"]
    out = []
    for ti, tr in enumerate(video_tracks[1:], start=1):
        for s in tr["segments"]:
            m = vids.get(s["material_id"])
            if not m or m.get("type") != "photo" or not m["path"].lower().endswith(".png"):
                continue
            name = Path(m["path"]).name
            if any(k in name for k in EXCLUDE):
                continue
            kf = {k["property_type"]: k["keyframe_list"] for k in s.get("common_keyframes", [])}
            sc = kf["KFTypeScaleX"][-1]["values"][0] if kf.get("KFTypeScaleX") else s["clip"]["scale"]["x"]
            tx, ty = s["clip"]["transform"]["x"], s["clip"]["transform"]["y"]
            f = min(W / m["width"], H / m["height"]) * sc
            cx, cy = W / 2 + tx * W / 2, H / 2 - ty * H / 2
            bx = alpha_box(m["path"]) or (0, 0, m["width"], m["height"])
            x0, y0 = cx - m["width"] * f / 2, cy - m["height"] * f / 2
            box = (x0 + bx[0] * f, y0 + bx[1] * f, x0 + bx[2] * f, y0 + bx[3] * f)
            if (box[2] - box[0]) * (box[3] - box[1]) > 0.8 * W * H:
                continue  # lớp phủ cả khung, không phải chữ
            a, b = seg_time(s)
            out.append({"name": name, "track": ti, "start": a, "end": b, "box": [round(v) for v in box]})
    return out


def text_issues(layers: list[dict], W: int, H: int) -> list[dict]:
    issues = []
    for L in layers:
        x0, y0, x1, y1 = L["box"]
        if x0 < -2 or y0 < -2 or x1 > W + 2 or y1 > H + 2:
            issues.append({"level": "ERROR", "kind": "ra_ngoai_khung", "at": L["start"], "layers": [L["name"]],
                           "box": L["box"]})
        elif y1 > SAFE_BOTTOM * H and y0 < NOTE_Y_MIN:
            issues.append({"level": "WARN", "kind": "vung_nut_tiktok_duoi", "at": L["start"], "layers": [L["name"]],
                           "box": L["box"]})
        if x1 > SAFE_RIGHT * W and y1 > 0.45 * H and y0 < SAFE_BOTTOM * H:
            issues.append({"level": "WARN", "kind": "cot_nut_tiktok_phai", "at": L["start"], "layers": [L["name"]],
                           "box": L["box"]})
    seen = set()
    for i, A in enumerate(layers):
        for B in layers[i + 1:]:
            t0, t1 = max(A["start"], B["start"]), min(A["end"], B["end"])
            if t1 - t0 <= 0.02:
                continue
            ix = min(A["box"][2], B["box"][2]) - max(A["box"][0], B["box"][0])
            iy = min(A["box"][3], B["box"][3]) - max(A["box"][1], B["box"][1])
            if ix > OVERLAP_PX and iy > OVERLAP_PX:
                key = (A["name"].split("_")[0], B["name"].split("_")[0], round(t0, 1))
                if key in seen:
                    continue
                seen.add(key)
                issues.append({"level": "ERROR", "kind": "chu_de_nhau", "at": round(t0, 2), "until": round(t1, 2),
                               "layers": [A["name"], B["name"]], "overlap_px": [round(ix), round(iy)]})
    return issues


def words_between(words: list[tuple[str, float]], a: float, b: float) -> str:
    return " ".join(w for w, t in words if a <= t < b)


def audio_issues(d: dict, layers: list[dict], main: list[dict], voice_end: float | None) -> list[dict]:
    issues = []
    auds = {m["id"]: m for m in d["materials"]["audios"]}
    marks = [L["start"] for L in layers] + [s["start"] for s in main]
    for tr in d["tracks"]:
        if tr["type"] != "audio":
            continue
        for s in tr["segments"]:
            m = auds.get(s["material_id"], {})
            if "/sfx/" not in m.get("path", ""):
                continue
            a, _ = seg_time(s)
            if not any(abs(a - t) <= SFX_NEAR or 0 <= t - a <= 0.12 + SFX_NEAR for t in marks):
                issues.append({"level": "WARN", "kind": "sfx_khong_co_hinh", "at": round(a, 2),
                               "layers": [Path(m["path"]).name]})
    for s in main:
        if s["volume"] > 0 and not s["is_photo"]:
            issues.append({"level": "INFO", "kind": "clip_con_tieng", "at": round(s["start"], 2),
                           "layers": [s["src"]], "note": "chỉ được giữ tiếng ở khúc chèn mẹ nói tiếng Anh với con"})
        L = s["end"] - s["start"]
        if L < 2.0 or L > 7.0:
            issues.append({"level": "WARN", "kind": "do_dai_canh", "at": round(s["start"], 2),
                           "layers": [s["src"]], "note": f"{L:.1f} s (rule 2–7 s)"})
    dur = d["duration"] / US
    if voice_end is not None:
        if voice_end > dur + 0.05:
            issues.append({"level": "ERROR", "kind": "voice_bi_cat", "at": round(dur, 2),
                           "note": f"voice nói tới {voice_end:.2f} s nhưng video hết ở {dur:.2f} s"})
        elif dur - voice_end > 2.0:
            issues.append({"level": "WARN", "kind": "duoi_im_lang", "at": round(voice_end, 2),
                           "note": f"video còn {dur - voice_end:.1f} s sau chữ cuối"})
    if main and main[-1]["end"] < dur - 0.05:
        issues.append({"level": "ERROR", "kind": "man_hinh_den", "at": round(main[-1]["end"], 2),
                       "note": "track chính hết trước video"})
    for p, q in zip(main, main[1:]):
        if q["start"] - p["end"] > 0.05:
            issues.append({"level": "ERROR", "kind": "man_hinh_den", "at": round(p["end"], 2),
                           "note": f"khoảng trống {q['start'] - p['end']:.2f} s giữa 2 cảnh"})
    return issues


def main_track(d: dict) -> list[dict]:
    vids = {m["id"]: m for m in d["materials"]["videos"]}
    tr = next(t for t in d["tracks"] if t["type"] == "video")
    out = []
    for s in tr["segments"]:
        m = vids.get(s["material_id"], {})
        a, b = seg_time(s)
        out.append({"start": a, "end": b, "src": Path(m.get("path", "?")).name,
                    "in": round(s["source_timerange"]["start"] / US, 2) if s.get("source_timerange") else 0,
                    "volume": s.get("volume", 0) or 0, "is_photo": m.get("type") == "photo"})
    return out


def sync_sheets(preview: Path, rows: list[dict], out: Path, font: str | None) -> list[str]:
    from PIL import Image, ImageDraw, ImageFont
    fnt = ImageFont.truetype(font, 15) if font else ImageFont.load_default()
    tiles = []
    for i, r in enumerate(rows):
        t = (r["start"] + r["end"]) / 2
        tmp = out / f"_f{i:03d}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(preview), "-frames:v", "1",
                        "-vf", "scale=270:-2", str(tmp)], check=False)
        im = Image.open(tmp).convert("RGB") if tmp.exists() else Image.new("RGB", (270, 480), "gray")
        tile = Image.new("RGB", (270, im.height + 150), "white")
        tile.paste(im, (0, 0))
        dr = ImageDraw.Draw(tile)
        txt = f"#{i + 1} {r['start']:.1f}-{r['end']:.1f}s \n{r['src'][-14:]} @{r['in']}s\n" + wrap(r["said"] or "(không lời)", 28)
        dr.multiline_text((4, im.height + 3), txt, fill="black", font=fnt, spacing=2)
        tiles.append(tile)
        tmp.unlink(missing_ok=True)
    paths = []
    for k in range(0, len(tiles), 8):
        group = tiles[k:k + 8]
        h = max(t.height for t in group)
        sheet = Image.new("RGB", (270 * 4, h * ((len(group) + 3) // 4)), "white")
        for j, t in enumerate(group):
            sheet.paste(t, ((j % 4) * 270, (j // 4) * h))
        p = out / f"sync_{k // 8 + 1:02d}.jpg"
        sheet.save(p, quality=85)
        paths.append(str(p))
    return paths


def wrap(s: str, n: int) -> str:
    lines, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return "\n".join(lines[:6])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft", help="thư mục bản nháp CapCut (chứa draft_info.json)")
    ap.add_argument("--work", required=True, help="thư mục work/ của video (voice_map.json, fonts/)")
    ap.add_argument("--preview", help="preview_draft.mp4 (mặc định <work>/preview_draft.mp4)")
    a = ap.parse_args()

    from PIL import Image

    draft, work = Path(a.draft).expanduser(), Path(a.work).resolve()
    d = json.loads((draft / "draft_info.json").read_text())
    W, H = d["canvas_config"]["width"], d["canvas_config"]["height"]
    cache: dict[str, tuple | None] = {}

    def alpha_box(path: str):
        if path not in cache:
            try:
                im = Image.open(path)
                cache[path] = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox() if "A" in im.getbands() else None
            except OSError:
                cache[path] = None
        return cache[path]

    layers = overlay_layers(d, W, H, alpha_box)
    main = main_track(d)
    vm = work / "voice_map.json"
    words = []
    if vm.exists():
        words = sorted(((w, t) for w, t in json.loads(vm.read_text())["words"].values()), key=lambda x: x[1])
    voice_end = words[-1][1] if words else None

    issues = text_issues(layers, W, H) + audio_issues(d, layers, main, voice_end)
    for r in main:
        r["said"] = words_between(words, r["start"], r["end"])
    text_said = [{"layer": L["name"], "at": round(L["start"], 2),
                  "said": words_between(words, L["start"] - 0.3, L["start"] + 0.8)} for L in layers
                 if not L["name"].startswith("hook_small_") or L["name"].endswith("_00.png")]

    out = work / "review"
    out.mkdir(exist_ok=True)
    preview = Path(a.preview) if a.preview else work / "preview_draft.mp4"
    font = next((str(p) for p in (work / "fonts").glob("Montserrat-Bold.*")), None)
    sheets = sync_sheets(preview, main, out, font) if preview.exists() else []
    if not preview.exists():
        issues.append({"level": "ERROR", "kind": "thieu_preview", "note": f"chưa có {preview} — chạy render_preview.py"})

    issues.sort(key=lambda x: ({"ERROR": 0, "WARN": 1, "INFO": 2}[x["level"]], x.get("at", 0)))
    report = {"draft": str(draft), "duration": d["duration"] / US, "voice_end": voice_end,
              "issues": issues, "scenes": main, "text_vs_voice": text_said, "sync_sheets": sheets}
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = [f"Bản nháp {draft.name}: {report['duration']:.2f} s, voice tới {voice_end or 0:.2f} s, "
             f"{len(main)} cảnh, {len(layers)} lớp chữ/icon"]
    for x in issues:
        lines.append(f"[{x['level']}] {x['kind']} @ {x.get('at', '-')}s {' + '.join(x.get('layers', []))} {x.get('note', '')}"
                     + (f" đè {x['overlap_px']} px" if "overlap_px" in x else ""))
    lines.append("— Chữ trên hình ↔ lời đang nói:")
    lines += [f"  {t['at']:6.2f}s {t['layer']:<24} | {t['said']}" for t in text_said]
    lines.append("— Ảnh soát hình ↔ lời (phải xem): " + (", ".join(sheets) or "không có"))
    (out / "report.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    n_err = sum(x["level"] == "ERROR" for x in issues)
    print(f"REVIEW errors={n_err} warns={sum(x['level'] == 'WARN' for x in issues)} report={out / 'report.json'}")
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
