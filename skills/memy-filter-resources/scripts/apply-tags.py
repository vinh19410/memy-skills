#!/usr/bin/env python3
"""Gắn mã ý tưởng vào tên file resource (thêm tiền tố), có log để hoàn tác.

    IMG_8305.HEIC  + [Y011, Y014]  ->  Y011-Y014_IMG_8305.HEIC
    Y013.MOV       + [Y014]        ->  Y013-Y014.MOV          (file đã mang mã: gộp mã)
    Y011_IMG_1.MOV + [Y014]        ->  Y011-Y014_IMG_1.MOV
    IMG_7338.MOV   + [COMMON]      ->  COMMON_IMG_7338.MOV    (chưa xác định được ý tưởng)
    COMMON_IMG_7338.MOV + [Y015]   ->  Y015_IMG_7338.MOV      (có mã ý tưởng thì bỏ COMMON)

mapping.json: {"IMG_8305.HEIC": ["Y011", "Y014"], ...}  (tên file trong --dir)

    python3 apply-tags.py mapping.json --dir raw-resources          # xem trước
    python3 apply-tags.py mapping.json --dir raw-resources --apply  # đổi tên thật
    python3 apply-tags.py --undo --dir raw-resources                # hoàn tác lần đổi gần nhất
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

LOG = ".memy-tags-log.json"  # nằm trong --dir, mỗi lần --apply thêm 1 lô
CODE = re.compile(r"Y\d{3}|COMMON")  # COMMON = chưa xác định được ý tưởng, kho dùng chung


def split_tag(name: str) -> tuple[list[str], str]:
    """'Y011-Y014_IMG_1.MOV' -> ([Y011, Y014], 'IMG_1.MOV'); 'Y013.MOV' -> ([Y013], '.MOV')."""
    stem, ext = (name.rsplit(".", 1) + [""])[:2]
    ext = f".{ext}" if ext else ""
    head, _, rest = stem.partition("_")
    codes = head.split("-")
    if all(CODE.fullmatch(c) for c in codes):
        return codes, (rest + ext if rest else ext)
    return [], name


def new_name(name: str, add: list[str]) -> str:
    old, base = split_tag(name)
    codes = set(old) | set(add)
    if codes - {"COMMON"}:
        codes.discard("COMMON")  # đã xác định được ý tưởng thì rời kho chung
    codes = sorted(codes)
    if not base.startswith("."):
        return f"{'-'.join(codes)}_{base}"
    return f"{'-'.join(codes)}{base}"  # file chỉ có mã, vd. Y013.MOV


def load_log(d: Path) -> list[dict]:
    p = d / LOG
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mapping", nargs="?", help="file JSON {tên file: [mã Yxxx, ...]}")
    ap.add_argument("--dir", default="raw-resources")
    ap.add_argument("--apply", action="store_true", help="đổi tên thật (mặc định chỉ xem trước)")
    ap.add_argument("--undo", action="store_true", help="hoàn tác lô đổi tên gần nhất")
    a = ap.parse_args()
    d = Path(a.dir)
    if not d.is_dir():
        sys.exit(f"LỖI: không có thư mục {d}")

    if a.undo:
        log = load_log(d)
        if not log:
            sys.exit("Không có lô đổi tên nào để hoàn tác.")
        batch = log.pop()
        for old, new in reversed(batch["renames"]):
            if (d / new).exists() and not (d / old).exists():
                (d / new).rename(d / old)
                print(f"  {new} -> {old}")
            else:
                print(f"  BỎ QUA {new}: không còn file, hoặc {old} đã tồn tại")
        (d / LOG).write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Đã hoàn tác lô {batch['at']}.")
        return

    if not a.mapping:
        sys.exit("LỖI: cần file mapping.json (hoặc --undo).")
    mapping = json.loads(Path(a.mapping).read_text(encoding="utf-8"))
    plan, errors = [], []
    targets = set()
    for name, codes in mapping.items():
        bad = [c for c in codes if not CODE.fullmatch(c)]
        if bad or not codes:
            errors.append(f"{name}: mã không hợp lệ {bad or codes}")
            continue
        if not (d / name).is_file():
            errors.append(f"{name}: không có trong {d}")
            continue
        nn = new_name(name, codes)
        if nn == name:
            continue
        if (d / nn).exists() or nn in targets:
            errors.append(f"{name}: tên mới {nn} đã tồn tại")
            continue
        targets.add(nn)
        plan.append((name, nn))

    for old, new in plan:
        print(f"  {old}  ->  {new}")
    for e in errors:
        print(f"  LỖI {e}")
    if errors:
        sys.exit("Sửa mapping rồi chạy lại; chưa đổi tên file nào.")
    if not plan:
        print("Không có gì để đổi.")
        return
    if not a.apply:
        print(f"\n(xem trước) {len(plan)} file. Thêm --apply để đổi tên.")
        return
    for old, new in plan:
        (d / old).rename(d / new)
    log = load_log(d)
    log.append({"at": datetime.now().isoformat(timespec="seconds"), "renames": plan})
    (d / LOG).write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nĐã đổi tên {len(plan)} file. Hoàn tác: python3 apply-tags.py --undo --dir {d}")


if __name__ == "__main__":
    main()
