#!/usr/bin/env python3
"""Khảo sát thư mục resource lẫn lộn để gắn mã ý tưởng (Yxxx).

Đọc các ý tưởng được yêu cầu từ tab "Kho ý tưởng" (link CSV công khai của sheet),
rồi với mỗi file chưa gắn mã trong thư mục resource: lấy metadata (loại, ngày quay,
thời lượng, khung, trùng lặp) và làm 1 ảnh xem nhanh (video: lưới khung hình theo
thời gian; ảnh: bản JPG nhỏ). Không đổi tên, không xoá gì.

    python3 survey.py Y011 Y013 Y014
    python3 survey.py Y011,Y014 --dir raw-resources --out /tmp/memy-filter

Kết quả: <out>/survey.json + <out>/sheets/<tên file>.jpg
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import sys
import urllib.parse
import urllib.request
from pathlib import Path

SPREADSHEET_ID = os.environ.get("MEMY_SHEET_ID", "")  # ID Google Sheet content, đặt ở mỗi máy (xem README)


def sheet_id() -> str:
    if not SPREADSHEET_ID:
        sys.exit("LỖI: chưa đặt biến môi trường MEMY_SHEET_ID (ID Google Sheet Content Management).")
    return SPREADSHEET_ID
IDEAS = "Kho ý tưởng"
IDEA_FIELDS = [  # cột giúp đoán resource thuộc ý tưởng nào
    "Ý tưởng / Chủ đề", "Loại content", "Ngày thêm", "Trạng thái ý tưởng", "Hook / Tiêu đề",
    "Outline", "Gợi ý hình ảnh / quay", "Kịch bản (< 60s)", "Ghi chú",
]
VIDEO_EXT = {".mov", ".mp4", ".m4v"}
IMAGE_EXT = {".heic", ".jpg", ".jpeg", ".png"}
AUDIO_EXT = {".m4a", ".mp3", ".wav", ".aac"}


def norm_code(raw: str) -> str:
    m = re.fullmatch(r"[Yy]?\s*0*(\d+)", raw.strip())
    if not m:
        sys.exit(f"LỖI: mã ý tưởng '{raw}' không đúng dạng Yxxx.")
    return f"Y{int(m.group(1)):03d}"


def tags_of(name: str) -> list[str]:
    """Mã đã gắn ở đầu tên file: 'Y011-Y014_IMG_1.MOV' -> [Y011, Y014]; 'Y013.MOV' -> [Y013];
    'COMMON_IMG_1.MOV' -> [COMMON]."""
    head = name.split("_", 1)[0] if "_" in name else Path(name).stem
    codes = head.split("-")
    return codes if all(re.fullmatch(r"Y\d{3}|COMMON", c) for c in codes) else []


def read_ideas(codes: list[str]) -> dict[str, dict]:
    url = (f"https://docs.google.com/spreadsheets/d/{sheet_id()}/gviz/tq?tqx=out:csv&sheet="
           + urllib.parse.quote(IDEAS))
    with urllib.request.urlopen(url, timeout=30) as r:
        rows = list(csv.reader(io.StringIO(r.read().decode("utf-8"))))
    head = [h.strip() for h in rows[0]]
    found = {}
    for row in rows[1:]:
        rec = {h: (row[i].strip() if i < len(row) else "") for i, h in enumerate(head)}
        code = rec.get("Mã ý tưởng", "")
        if code in codes:
            found[code] = {k: rec.get(k, "") for k in IDEA_FIELDS}
    missing = [c for c in codes if c not in found]
    if missing:
        sys.exit(f"LỖI: không thấy {', '.join(missing)} trong tab '{IDEAS}'.")
    return found


def run(*cmd: str) -> str:
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def probe(path: Path) -> dict:
    out = run("ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path))
    try:
        data = json.loads(out)
    except json.JSONDecodeError:
        return {}
    fmt = data.get("format", {})
    tags = {k.lower(): v for k, v in fmt.get("tags", {}).items()}
    info = {"duration_s": round(float(fmt["duration"]), 1) if fmt.get("duration") not in (None, "N/A") else None,
            "taken": tags.get("com.apple.quicktime.creationdate") or tags.get("creation_time"),
            "has_location": "com.apple.quicktime.location.iso6709" in tags}
    for s in data.get("streams", []):
        if s.get("codec_type") == "video" and s.get("width"):
            w, h = s["width"], s["height"]
            rot = abs(int((s.get("tags", {}) or {}).get("rotate", 0) or 0))
            for sd in s.get("side_data_list", []) or []:
                rot = abs(int(sd.get("rotation", rot) or rot))
            if rot in (90, 270):
                w, h = h, w
            info["size"] = f"{w}x{h}"
            info["orientation"] = "dọc" if h > w else "ngang"
            break
    info["has_audio"] = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
    return info


def image_taken(path: Path) -> str | None:
    out = run("mdls", "-raw", "-name", "kMDItemContentCreationDate", str(path))
    return out.strip() if out and out.strip() != "(null)" else None


def fingerprint(path: Path) -> str:
    h = hashlib.sha1(str(path.stat().st_size).encode())
    with path.open("rb") as f:
        h.update(f.read(4 << 20))
    return h.hexdigest()


def find_ffmpeg() -> tuple[str, bool]:
    """ffmpeg có bộ lọc drawtext (ghi giây lên ô) nếu có; ưu tiên bản của reelcrew."""
    cands = [str(Path.home() / ".reelcrew/runtime/ffmpeg/ffmpeg"), shutil.which("ffmpeg") or ""]
    for c in cands:
        if c and Path(c).exists() and "drawtext" in run(c, "-hide_banner", "-filters"):
            return c, True
    if not shutil.which("ffmpeg"):
        sys.exit("LỖI: chưa cài ffmpeg.")
    return "ffmpeg", False


def video_sheet(path: Path, dest: Path, duration: float | None, frames: int,
                ffmpeg: str, label: bool) -> list[float]:
    """Lưới 4 cột, `frames` khung đều theo thời gian; trả về giây của từng ô (trái→phải, trên→dưới)."""
    dur = duration or 1.0
    times = [round(dur * (i + 0.5) / frames, 1) for i in range(frames)]
    tmp = Path(tempfile.mkdtemp(prefix="memy-sheet-"))
    try:
        for i, t in enumerate(times):
            vf = "scale=300:300:force_original_aspect_ratio=decrease,pad=300:300:(ow-iw)/2:(oh-ih)/2:color=black"
            if label:
                vf += (f",drawtext=text='{i + 1}  {t:g}s':x=10:y=10:fontsize=22:fontcolor=yellow"
                       ":box=1:boxcolor=black@0.6:boxborderw=6")
            subprocess.run([ffmpeg, "-v", "error", "-y", "-ss", str(t), "-i", str(path), "-frames:v", "1",
                            "-vf", vf, str(tmp / f"f{i:03d}.png")], capture_output=True)
        got = sorted(tmp.glob("f*.png"))
        if not got:
            return []
        cols = 4
        rows = (len(got) + cols - 1) // cols
        subprocess.run([ffmpeg, "-v", "error", "-y", "-i", str(tmp / "f%03d.png"),
                        "-vf", f"tile={cols}x{rows}", "-frames:v", "1", "-q:v", "4", str(dest)],
                       capture_output=True)
        return times[:len(got)] if dest.exists() else []
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def image_sheet(path: Path, dest: Path) -> bool:
    p = subprocess.run(["sips", "-s", "format", "jpeg", "-Z", "700", str(path), "--out", str(dest)],
                       capture_output=True, text=True)
    return p.returncode == 0 and dest.exists()


HALLUCINATION = ("subscribe", "đăng ký kênh", "la la school", "ghiền mì gõ", "cảm ơn các bạn đã theo dõi")


def transcribe(path: Path, out: Path) -> dict:
    """Chép lời nói bằng Whisper chạy trên máy (qua reelcrew), không gửi âm thanh ra ngoài.

    Whisper hay bịa câu kiểu "hãy subscribe…" trên clip im lặng / chỉ có tiếng nền,
    nên tính độ phủ lời nói và gắn cờ `unreliable` khi lời quá thưa hoặc khớp câu bịa quen.
    """
    if not shutil.which("reelcrew"):
        return {"error": "chưa cài reelcrew → bỏ qua chép lời, phân loại bằng khung hình"}
    tdir = out / "transcripts"
    subprocess.run(["reelcrew", "transcribe", str(path), "--out-dir", str(tdir), "--lang", "vi,en",
                    "--adapter", "whisper"], capture_output=True, text=True)
    wj = tdir / f"{path.stem}.words.json"
    if not wj.exists():
        return {"error": "reelcrew transcribe không ra kết quả"}
    data = json.loads(wj.read_text(encoding="utf-8"))
    words = [w for w in data.get("words", []) if not w.get("audio_event")]
    text = " ".join(w["text"] for w in words).strip()
    dur = max(data.get("audio_duration_ms") or 1, 1)
    span = sum(max(0, w["end_ms"] - w["start_ms"]) for w in words)
    coverage = round(span / dur, 2)
    unreliable = (not words or coverage < 0.15
                  or any(h in text.lower() for h in HALLUCINATION))
    return {"text": text[:1500], "speech_coverage": coverage, "unreliable": unreliable}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("codes", nargs="+", help="mã ý tưởng: Y011 Y013 hoặc Y011,Y013")
    ap.add_argument("--dir", default="raw-resources", help="thư mục resource lẫn lộn")
    ap.add_argument("--out", required=True, help="thư mục ghi survey.json + ảnh xem nhanh")
    ap.add_argument("--frames", type=int, default=12, help="số khung mỗi video (mặc định 12)")
    ap.add_argument("--all", action="store_true", help="khảo sát cả file đã gắn mã")
    ap.add_argument("--transcribe", nargs="+", metavar="FILE",
                    help="chỉ chép lời các file này (tên trong --dir) rồi ghi thêm vào survey.json có sẵn")
    a = ap.parse_args()

    codes = sorted({norm_code(c) for raw in a.codes for c in raw.split(",") if c.strip()})
    src = Path(a.dir)
    if not src.is_dir():
        sys.exit(f"LỖI: không có thư mục {src}")
    out = Path(a.out)
    (out / "sheets").mkdir(parents=True, exist_ok=True)

    if a.transcribe:
        sj = out / "survey.json"
        if not sj.exists():
            sys.exit("LỖI: chạy khảo sát trước (không có --transcribe), rồi mới chép lời.")
        result = json.loads(sj.read_text(encoding="utf-8"))
        by_name = {r["file"]: r for r in result["files"]}
        for name in a.transcribe:
            if name not in by_name or not (src / name).exists():
                print(f"  {name}: không có trong {src}, bỏ qua")
                continue
            by_name[name]["speech"] = tr = transcribe(src / name, out)
            flag = " (KHÔNG TIN ĐƯỢC: gần như không có lời, Whisper có thể bịa)" if tr.get("unreliable") else ""
            print(f"  {name}: {tr.get('error') or tr['text'][:300]}{flag}")
        sj.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return

    ideas = read_ideas(codes)
    ff = find_ffmpeg()
    files, seen = [], {}
    def order(p: Path) -> tuple:
        copy = re.search(r" \d+$", p.stem) is not None  # "IMG_8310 2.MOV" = bản sao của Finder
        return (re.sub(r" \d+$", "", p.stem), copy, p.name)

    for f in sorted((p for p in src.iterdir() if p.is_file() and not p.name.startswith(".")), key=order):
        ext = f.suffix.lower()
        kind = ("video" if ext in VIDEO_EXT else "image" if ext in IMAGE_EXT
                else "audio" if ext in AUDIO_EXT else "other")
        tagged = tags_of(f.name)
        rec = {"file": f.name, "kind": kind, "tagged": tagged, "mb": round(f.stat().st_size / 1e6, 1)}
        fp = fingerprint(f)
        if fp in seen:
            rec["duplicate_of"] = seen[fp]
        else:
            seen[fp] = f.name
        # file COMMON vẫn được xem lại mỗi lần: kho dùng chung có thể khớp ý tưởng mới
        if tagged and tagged != ["COMMON"] and not a.all:
            rec["skipped"] = "đã gắn mã"
            files.append(rec)
            continue
        if kind in ("video", "audio"):
            rec.update(probe(f))
        if kind == "image":
            rec["taken"] = image_taken(f)
        if "duplicate_of" not in rec and kind in ("video", "image"):
            dest = out / "sheets" / f"{f.name}.jpg"
            if kind == "video":
                rec["frame_times_s"] = video_sheet(f, dest, rec.get("duration_s"), a.frames, *ff)
                ok = bool(rec["frame_times_s"])
            else:
                ok = image_sheet(f, dest)
            rec["sheet"] = str(dest) if ok else None
        files.append(rec)

    result = {"dir": str(src.resolve()), "ideas": ideas, "files": files}
    (out / "survey.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Ý tưởng: {', '.join(f'{c} – {ideas[c]['Ý tưởng / Chủ đề'][:60]}' for c in codes)}")
    todo = [r for r in files if not r.get("skipped")]
    print(f"{len(todo)} file cần xem, {len(files) - len(todo)} file đã gắn mã (bỏ qua)\n")
    for r in files:
        bits = [r["kind"], f"{r['mb']}MB"]
        for k in ("duration_s", "size", "taken"):
            if r.get(k):
                bits.append(f"{r[k]}s" if k == "duration_s" else str(r[k]))
        if r.get("duplicate_of"):
            bits.append(f"TRÙNG với {r['duplicate_of']}")
        if r.get("skipped"):
            bits.append(f"đã gắn {'-'.join(r['tagged'])}")
        print(f"  {r['file']}: {' · '.join(bits)}")
    print(f"\nĐã ghi {out / 'survey.json'} và ảnh xem nhanh ở {out / 'sheets'}")


if __name__ == "__main__":
    main()
