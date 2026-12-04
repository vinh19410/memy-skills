#!/usr/bin/env python3
"""Chuẩn bị thư mục dựng video cho một ý tưởng Yxxx (bước 1 của memy-editor).

Đọc ý tưởng ở tab "Kho ý tưởng" (link CSV công khai), lọc file trong raw-resources/ mang mã đó,
rồi tạo thư mục video theo cấu trúc mục 3 của rule-edit-video-capcut.md:

    <đích>/script.md      kịch bản lấy từ sheet (không đè nếu đã có)
    <đích>/resources/     clip .MOV chép nguyên, ảnh .HEIC/.PNG -> .jpg, audio -> giữ đuôi
    <đích>/work/          script + fonts/ sfx/ finish_refs/ broll/ (shade_top, sticker) của video mẫu

Mặc định chỉ xem trước; thêm --apply để ghi. Không bao giờ xoá/đổi tên file trong raw-resources/.

    python3 prepare-video.py Y014
    python3 prepare-video.py Y014 --apply
    python3 prepare-video.py Y011 --kind review --format voiceover --dest y011-review-mum-milk --apply
    python3 prepare-video.py Y016 --kind sharing --format talk --apply
    python3 prepare-video.py Y014 --with COMMON_IMG_9897.HEIC --apply

Dòng cuối in `PREPARE {json}` cho agent đọc.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

SPREADSHEET_ID = os.environ.get("MEMY_SHEET_ID", "")  # ID Google Sheet content, đặt ở mỗi máy (xem README)


def sheet_id() -> str:
    if not SPREADSHEET_ID:
        sys.exit("LỖI: chưa đặt biến môi trường MEMY_SHEET_ID (ID Google Sheet Content Management).")
    return SPREADSHEET_ID
IDEAS = "Kho ý tưởng"
RULE_FILE = "rule-edit-video-capcut.md"  # đánh dấu thư mục project kênh


def find_root() -> Path:
    """Thư mục project kênh: biến MEMY_PROJECT_DIR, rồi thư mục hiện tại (hoặc cha của nó) có RULE_FILE,
    rồi vị trí skill khi cài trong project (.claude/skills/memy-editor/scripts). Cài global thì skill nằm ở
    ~/.claude/skills nên phải dựa vào thư mục đang chạy."""
    env = os.environ.get("MEMY_PROJECT_DIR")
    if env:
        return Path(env).expanduser().resolve()
    cwd = Path.cwd().resolve()
    for d in [cwd, *cwd.parents, Path(__file__).resolve().parents[4]]:
        if (d / RULE_FILE).exists():
            return d
    return cwd


ROOT = find_root()
KINDS = ["sharing", "review", "daily", "interacting"]  # dạng content (rule-viet-kich-ban mục 1)
FORMATS = {  # định dạng dựng = nguồn tiếng của video
    "voiceover": "voice thu riêng (.m4a) + B-roll tắt tiếng",
    "talk": "ghép take mẹ nói trước camera + B-roll, thu bù câu thiếu",
    "novoice": "không voice-over: tiếng thật + chữ trên video",
}
# (dạng, định dạng) -> video mẫu gần nhất; chữ trên video theo dạng (rule mục 8): sharing = reel mẫu,
# review = nhãn khung trắng, daily/interacting = khối chữ trắng ("Clip khác").
TEMPLATES = {
    ("sharing", "voiceover"): "sharing-cach-lam-khan-uot",
    ("sharing", "talk"): "y016-nhan-ban-the-den-trang-do",
    ("review", "voiceover"): "review-buzu",
    ("review", "talk"): "review-buzu",
    ("daily", "novoice"): "morning-routine-em-be-3th",
    ("daily", "voiceover"): "y013-daily-day-12-morning-routine",
    ("interacting", "voiceover"): "y013-daily-day-12-morning-routine",
}
WORK_DIRS = ["fonts", "sfx", "finish_refs"]
BROLL_KEEP = ["shade_top.png", "sticker_flower.png"]
VIDEO_EXT = {".mov", ".mp4", ".m4v"}
IMAGE_EXT = {".heic", ".heif", ".jpg", ".jpeg", ".png"}
AUDIO_EXT = {".m4a", ".mp3", ".wav", ".aac"}
SCRIPT_FIELDS = ["Hook / Tiêu đề", "Chủ đề nhắm tới", "Outline", "Gợi ý hình ảnh / quay",
                 "Kịch bản (< 60s)", "CTA", "Hashtag", "Ghi chú"]


def norm_code(raw: str) -> str:
    m = re.fullmatch(r"[Yy]?\s*0*(\d+)", raw.strip())
    if not m:
        sys.exit(f"LỖI: mã ý tưởng '{raw}' không đúng dạng Yxxx.")
    return f"Y{int(m.group(1)):03d}"


def tags_of(name: str) -> list[str]:
    """'Y011-Y014_IMG_1.MOV' -> [Y011, Y014]; 'Y013.MOV' -> [Y013]; 'COMMON_IMG_1.MOV' -> [COMMON]."""
    head = name.split("_", 1)[0] if "_" in name else Path(name).stem
    codes = head.split("-")
    return codes if all(re.fullmatch(r"Y\d{3}|COMMON", c) for c in codes) else []


def bare_name(name: str) -> str:
    """Bỏ tiền tố mã: 'Y011-Y014_IMG_8433.MOV' -> 'IMG_8433.MOV'; 'Y013.MOV' -> 'Y013.MOV'."""
    if tags_of(name) and "_" in name:
        return name.split("_", 1)[1]
    return name


def clip_tag(name: str) -> str:
    """Tag số để gọi clip trong build_draft.py: số dài nhất trong tên gốc (IMG_8433 -> 8433)."""
    nums = re.findall(r"\d{3,}", Path(bare_name(name)).stem)
    return max(nums, key=len) if nums else Path(bare_name(name)).stem


def read_idea(code: str) -> dict[str, str]:
    url = (f"https://docs.google.com/spreadsheets/d/{sheet_id()}/gviz/tq?tqx=out:csv&sheet="
           + urllib.parse.quote(IDEAS))
    with urllib.request.urlopen(url, timeout=30) as r:
        rows = list(csv.reader(io.StringIO(r.read().decode("utf-8"))))
    head = [h.strip() for h in rows[0]]
    for row in rows[1:]:
        rec = {h: (row[i].strip() if i < len(row) else "") for i, h in enumerate(head)}
        if rec.get("Mã ý tưởng") == code:
            return rec
    sys.exit(f"LỖI: không thấy {code} trong tab '{IDEAS}'.")


def guess_kind(idea: dict[str, str]) -> str:
    t = idea.get("Loại content", "").lower()
    if "review" in t:
        return "review"
    if "daily" in t or "vlog" in t:
        return "daily"
    if "interact" in t or "tương tác" in t or "nhả vía" in t or "đồng cảm" in t:
        return "interacting"
    return "sharing"


def guess_format(kind: str) -> str:
    return "novoice" if kind == "daily" else "voiceover"


def pick_template(kind: str, fmt: str) -> str:
    """Mẫu của đúng cặp; thiếu cặp thì lấy mẫu cùng dạng (giữ kiểu chữ), rồi tới mẫu cùng định dạng."""
    if (kind, fmt) in TEMPLATES:
        return TEMPLATES[(kind, fmt)]
    for (k, _), tpl in TEMPLATES.items():
        if k == kind:
            return tpl
    return TEMPLATES[("sharing", "voiceover")]


def slugify(text: str, words: int = 4) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    text = re.sub(r"\(.*?\)", " ", text)
    parts = re.findall(r"[a-z0-9]+", text)
    return "-".join(parts[:words]) or "video"


def find_dest(code: str, kind: str, idea: dict[str, str], dest: str | None) -> Path:
    if dest:
        return (ROOT / dest).resolve()
    existing = sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name.lower().startswith(code.lower() + "-"))
    if existing:  # thư mục người dùng tạo sẵn (vd. y014-sharing-kich-sua)
        return existing[0]
    return ROOT / f"{code.lower()}-{kind}-{slugify(idea.get('Ý tưởng / Chủ đề', ''))}"


def pick_files(raw: Path, code: str, extra: list[str]) -> tuple[list[Path], list[Path]]:
    files = sorted(p for p in raw.iterdir() if p.is_file() and not p.name.startswith("."))
    mine = [p for p in files if code in tags_of(p.name)]
    for name in extra:
        p = raw / name
        if not p.is_file():
            sys.exit(f"LỖI: không có file '{name}' trong {raw}.")
        if p not in mine:
            mine.append(p)
    common = [p for p in files if tags_of(p.name) == ["COMMON"] and p not in mine]
    return mine, common


def target_name(p: Path) -> str:
    ext = p.suffix.lower()
    stem = Path(bare_name(p.name)).stem
    if ext in IMAGE_EXT:
        return stem + ".jpg"
    return stem + ext


def script_md(code: str, idea: dict[str, str], kind: str, fmt: str, template: str) -> str:
    lines = [f"# {code} – {idea.get('Ý tưởng / Chủ đề', '')}", "",
             f"- Dạng content: **{kind}** · Gắn giỏ: {'có' if kind == 'review' else 'không'}",
             f"- Định dạng dựng: **{fmt}** ({FORMATS[fmt]}) · mẫu dựng: `{template}/work/`",
             "- Nguồn ý tưởng: … · Cặp cross-promo: …",
             f"- Loại content trên sheet: {idea.get('Loại content', '')} · Hợp kênh: {idea.get('Hợp kênh', '')}",
             "- Nguồn: tab *Kho ý tưởng* (Content Management). Sửa kịch bản ở đây rồi dựng lại; "
             "soát hook 3 lớp + từ cấm TikTok (rule mục 4) trước khi duyệt.", ""]
    for f in SCRIPT_FIELDS:
        v = idea.get(f, "")
        if v:
            lines += [f"## {f}", "", v, ""]
    return "\n".join(lines)


def convert_image(src: Path, dst: Path) -> None:
    if src.suffix.lower() in {".jpg", ".jpeg"}:
        shutil.copy2(src, dst)
        return
    p = subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "95", str(src), "--out", str(dst)],
                       capture_output=True, text=True)
    if p.returncode != 0 or not dst.exists():
        sys.exit(f"LỖI: không đổi được {src.name} sang JPG: {p.stderr.strip()}")


def main() -> None:
    if not (ROOT / RULE_FILE).exists():
        sys.exit(f"LỖI: không thấy {RULE_FILE} ở {ROOT}. Chạy trong thư mục project kênh "
                 "hoặc đặt MEMY_PROJECT_DIR.")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("code", help="mã ý tưởng, vd. Y014")
    ap.add_argument("--kind", choices=KINDS, help="dạng content (mặc định đoán từ cột Loại content)")
    ap.add_argument("--format", dest="fmt", choices=sorted(FORMATS),
                    help="định dạng dựng (mặc định: daily -> novoice, còn lại -> voiceover)")
    ap.add_argument("--template", help="thư mục video mẫu để chép work/ (mặc định theo --kind + --format)")
    ap.add_argument("--dest", help="thư mục đích (tương đối với project); mặc định yNNN-<loại>-<slug>")
    ap.add_argument("--dir", default="raw-resources", help="thư mục resource đã gắn mã")
    ap.add_argument("--with", dest="extra", action="append", default=[],
                    help="thêm file (tên trong raw-resources, vd. COMMON_IMG_1.MOV); lặp lại được")
    ap.add_argument("--apply", action="store_true", help="ghi thật (mặc định chỉ xem trước)")
    a = ap.parse_args()

    code = norm_code(a.code)
    idea = read_idea(code)
    kind = a.kind or guess_kind(idea)
    fmt = a.fmt or guess_format(kind)
    template = a.template or pick_template(kind, fmt)
    tpl_work = ROOT / template / "work"
    if not tpl_work.is_dir():
        sys.exit(f"LỖI: không có {tpl_work}.")
    raw = (ROOT / a.dir).resolve()
    mine, common = pick_files(raw, code, a.extra)
    dest = find_dest(code, kind, idea, a.dest)
    res, work = dest / "resources", dest / "work"

    plan_res = []
    for p in mine:
        ext = p.suffix.lower()
        role = "video" if ext in VIDEO_EXT else "image" if ext in IMAGE_EXT else "audio" if ext in AUDIO_EXT else "other"
        plan_res.append({"src": p.name, "dst": target_name(p), "tag": clip_tag(p.name), "role": role,
                         "exists": (res / target_name(p)).exists()})
    dup = {d["dst"] for d in plan_res if [x["dst"] for x in plan_res].count(d["dst"]) > 1}
    if dup:
        sys.exit(f"LỖI: trùng tên đích {sorted(dup)} — đổi tên file trong raw-resources trước.")

    print(f"{code}: {idea.get('Ý tưởng / Chủ đề', '')}")
    print(f"  dạng: {kind}{'' if a.kind else ' (đoán từ sheet)'} · định dạng: {fmt}"
          f"{'' if a.fmt else ' (mặc định)'} · mẫu: {template} · đích: {dest.relative_to(ROOT)}")
    print(f"  resource ({len(plan_res)} file):")
    for d in plan_res:
        print(f"    {d['src']:<48} -> resources/{d['dst']:<22} tag {d['tag']:<8} {d['role']}"
              + ("  (đã có, bỏ qua)" if d["exists"] else ""))
    if not plan_res:
        print("  !! không có file nào mang mã này — chạy memy-filter-resources trước.")
    if common:
        print(f"  COMMON có thể dùng làm B-roll ({len(common)}): " + ", ".join(p.name for p in common))
    has_voice = any(d["role"] == "audio" for d in plan_res)
    if not has_voice and fmt == "voiceover":
        print("  !! định dạng voiceover mà chưa có file voice (.m4a/.mp3/.wav) — hỏi người dùng gửi voice.")

    if a.apply:
        res.mkdir(parents=True, exist_ok=True)
        work.mkdir(parents=True, exist_ok=True)
        for d in plan_res:
            if d["exists"]:
                continue
            src, dst = raw / d["src"], res / d["dst"]
            if d["role"] == "image":
                convert_image(src, dst)
            else:
                shutil.copy2(src, dst)
        for py in sorted(tpl_work.glob("*.py")):
            if not (work / py.name).exists():
                shutil.copy2(py, work / py.name)
        for sub in WORK_DIRS:
            if (tpl_work / sub).is_dir() and not (work / sub).exists():
                shutil.copytree(tpl_work / sub, work / sub)
        (work / "broll").mkdir(exist_ok=True)
        for f in BROLL_KEEP:
            srcs = [tpl_work / "broll" / f] + [ROOT / t / "work" / "broll" / f for t in TEMPLATES.values()]
            src = next((x for x in srcs if x.exists()), None)
            if src and not (work / "broll" / f).exists():
                shutil.copy2(src, work / "broll" / f)
        if not (dest / "script.md").exists():
            (dest / "script.md").write_text(script_md(code, idea, kind, fmt, template), encoding="utf-8")
        print(f"  Đã chuẩn bị {dest.relative_to(ROOT)}/ (script.md, resources/, work/).")
    else:
        print("  (xem trước — thêm --apply để ghi)")

    print("PREPARE " + json.dumps({
        "code": code, "kind": kind, "kind_from": "arg" if a.kind else "sheet", "format": fmt,
        "format_from": "arg" if a.fmt else "default", "template": template, "dest": str(dest.relative_to(ROOT)),
        "applied": a.apply, "resources": plan_res, "common": [p.name for p in common],
        "has_voice_file": has_voice, "idea_title": idea.get("Ý tưởng / Chủ đề", ""),
        "hook": idea.get("Hook / Tiêu đề", ""),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
