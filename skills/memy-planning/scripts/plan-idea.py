#!/usr/bin/env python3
"""Đưa một ý tưởng (mã Yxxx) từ sheet "Kho ý tưởng" sang sheet "Kế hoạch".

Script chỉ ĐỌC (link CSV công khai) và dựng sẵn các dòng; việc ghi do Claude in
Chrome dán vào sheet theo khối BROWSER_PLAN in ở cuối.

    python3 plan-idea.py Y011
    python3 plan-idea.py Y011 Y013 Y014       # nhiều mã → một khối dán, mã bài nối tiếp
    python3 plan-idea.py y11 --format "Ảnh cuộn (carousel)"
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import sys
import urllib.parse
import urllib.request

SPREADSHEET_ID = os.environ.get("MEMY_SHEET_ID", "")  # ID Google Sheet content, đặt ở mỗi máy (xem README)


def sheet_id() -> str:
    if not SPREADSHEET_ID:
        sys.exit("LỖI: chưa đặt biến môi trường MEMY_SHEET_ID (ID Google Sheet Content Management).")
    return SPREADSHEET_ID
IDEAS = "Kho ý tưởng"
PLAN = "Kế hoạch"

SOI_KY = "Mẹ Mỹ Soi Kỹ"
MET_RUOI = "Mẹ Mỹ Mét Rưỡi"
FB = "FB Mẹ Mỹ Mét Rưỡi"
# "Hợp kênh" -> kênh tạo bài GỐC ở Kế hoạch. Facebook ở "Cả 3 kênh" là đăng lại
# (tab "Đăng lại"), không phải bài gốc — theo tab Hướng dẫn của file.
CHANNELS = {
    "Chỉ Mẹ Mỹ Soi Kỹ": [SOI_KY],
    "Chỉ Mẹ Mỹ Mét Rưỡi": [MET_RUOI],
    "Cả 2 TikTok": [SOI_KY, MET_RUOI],
    "Cả 3 kênh": [SOI_KY, MET_RUOI],
    "Chỉ Facebook": [FB],
}
ANGLE_COL = {
    SOI_KY: "Góc khai thác cho Mẹ Mỹ Soi Kỹ (review)",
    MET_RUOI: "Góc khai thác cho Mẹ Mỹ Mét Rưỡi (sharing)",
}
FORMATS = ["Video nói trực tiếp", "Video vlog", "Ảnh cuộn (carousel)", "Livestream", "Bài viết + ảnh"]
STATUS_UPGRADABLE = {"", "Mới", "Để sau"}
AUTO_MARK = "(tự động)"  # cột công thức — không ghi đè


class Fail(SystemExit):
    def __init__(self, msg: str):
        super().__init__(f"LỖI: {msg}")


# ---------- đọc (link CSV công khai, không cần đăng nhập) ----------
def read_sheet(sheet: str) -> list[list[str]]:
    url = (f"https://docs.google.com/spreadsheets/d/{sheet_id()}/gviz/tq?tqx=out:csv&headers=1&sheet="
           + urllib.parse.quote(sheet))
    with urllib.request.urlopen(url, timeout=30) as r:
        return list(csv.reader(io.StringIO(r.read().decode("utf-8"))))


def q(sheet: str) -> str:
    return "'" + sheet.replace("'", "''") + "'"


def tsv_cell(v: str) -> str:
    """Một ô khi dán TSV vào Google Sheets: không tab/xuống dòng, không mở đầu bằng dấu nháy hay =+-@."""
    v = re.sub(r"\s*[\t\r\n]+\s*", " / ", v).strip()
    if v[:1] == '"':
        v = "“" + v[1:]
    if v and v[0] in "=+-@":
        v = "'" + v
    return v


def col_letter(i: int) -> str:
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


# ---------- logic ----------
def norm_code(raw: str) -> str:
    m = re.fullmatch(r"[Yy]?\s*0*(\d+)", raw.strip())
    if not m:
        raise Fail(f"mã ý tưởng '{raw}' không đúng dạng Yxxx.")
    return f"Y{int(m.group(1)):03d}"


def cell(row: list[str], i: int) -> str:
    return row[i].strip() if i < len(row) else ""


def guess_format(idea: dict) -> str:
    text = " ".join(idea.get(k, "") for k in ("Outline", "Gợi ý hình ảnh / quay", "Kịch bản (< 60s)")).lower()
    if re.search(r"ảnh\s*\d|carousel|ảnh cuộn", text) and "reel" not in text[:40]:
        return "Ảnh cuộn (carousel)"
    if idea.get("Loại content") == "Daily life":
        return "Video vlog"
    return "Video nói trực tiếp"


def build_rows(idea: dict, channels: list[str], first_no: int, fmt: str, plan_head: list[str]) -> list[dict]:
    codes = [f"B{first_no + i:03d}" for i in range(len(channels))]
    title = idea.get("Hook / Tiêu đề") or idea.get("Ý tưởng / Chủ đề", "")
    status = "2. Viết script" if idea.get("Kịch bản (< 60s)") else "1. Ý tưởng"
    rows = []
    for code, ch in zip(codes, channels):
        notes = [f"Từ Kho ý tưởng ({idea['Mã ý tưởng']}) · outline + kịch bản ở Kho ý tưởng"]
        angle = idea.get(ANGLE_COL.get(ch, ""), "")
        if angle:
            notes.append(f"Góc: {angle}")
        if len(channels) > 1 and idea.get("Cross-promo (dẫn qua kênh kia thế nào)"):
            notes.append(f"Cross-promo: {idea['Cross-promo (dẫn qua kênh kia thế nào)']}")
        if idea.get("Hợp kênh") == "Cả 3 kênh":
            notes.append("FB: đăng lại qua tab Đăng lại")
        values = {
            "Mã bài": code,
            "Mã ý tưởng": idea["Mã ý tưởng"],
            "Tiêu đề / Hook": title,
            "Kênh": ch,
            "Loại content": idea.get("Loại content", ""),
            "Định dạng": fmt,
            "Người phụ trách": "Mình",
            "Trạng thái": status,
            "Bài liên quan kênh kia (cross-promo)": ", ".join(c for c in codes if c != code),
            "Ghi chú": " · ".join(notes),
        }
        unknown = set(values) - set(plan_head)
        if unknown:
            raise Fail(f"sheet Kế hoạch thiếu cột {sorted(unknown)} — cấu trúc đã đổi, sửa script trước.")
        rows.append(values)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("codes", nargs="+", help="mã ý tưởng, vd. Y011 Y013 (chấp nhận y11, 11, 'Y011,Y013')")
    ap.add_argument("--format", choices=FORMATS, help="Định dạng (áp cho mọi mã); bỏ trống thì đoán theo outline")
    ap.add_argument("--channels", help=f"ghi đè kênh, phân tách bằng dấu phẩy ({SOI_KY}, {MET_RUOI}, {FB})")
    ap.add_argument("--force", action="store_true", help="vẫn tạo dù ý tưởng đã có bài trong Kế hoạch")
    a = ap.parse_args()

    codes = list(dict.fromkeys(norm_code(c) for raw in a.codes for c in raw.split(",") if c.strip()))
    ideas = read_sheet(IDEAS)
    plan = read_sheet(PLAN)
    ih, ph = ideas[0], plan[0]
    idx = {h: i for i, h in enumerate(ih)}
    pidx = {h: i for i, h in enumerate(ph)}
    data_rows = [(n, r) for n, r in enumerate(plan[1:], start=2) if cell(r, 0)]
    nums = [int(m.group(1)) for _, r in data_rows if (m := re.fullmatch(r"B(\d+)", cell(r, 0)))]
    next_no = max(nums, default=0) + 1
    status_i = idx.get("Trạng thái ý tưởng")

    all_rows, statuses, skipped = [], [], []
    for code in codes:
        hit = [(n, r) for n, r in enumerate(ideas[1:], start=2) if cell(r, 0).upper() == code]
        if not hit:
            skipped.append(f"{code}: không thấy trong tab {IDEAS}")
            continue
        idea_row_no, raw = hit[0]
        idea = {h: cell(raw, i) for h, i in idx.items() if h}
        existing = [cell(r, 0) for _, r in data_rows if cell(r, pidx["Mã ý tưởng"]).upper() == code]
        if existing and not a.force:
            skipped.append(f"{code}: đã có bài trong Kế hoạch: {', '.join(existing)} (thêm --force nếu muốn tạo thêm)")
            continue
        if a.channels:
            channels = [c.strip() for c in a.channels.split(",") if c.strip()]
            bad = [c for c in channels if c not in (SOI_KY, MET_RUOI, FB)]
            if bad:
                raise Fail(f"kênh không hợp lệ: {bad}")
        else:
            fit = idea.get("Hợp kênh", "")
            if fit not in CHANNELS:
                skipped.append(f"{code}: 'Hợp kênh' = '{fit}' chưa biết map, dùng --channels")
                continue
            channels = CHANNELS[fit]
        fmt = a.format or guess_format(idea)
        rows = build_rows(idea, channels, next_no, fmt, ph)
        next_no += len(rows)
        all_rows += rows
        print(f"Ý tưởng {code} (dòng {idea_row_no} tab {IDEAS}): {idea.get('Ý tưởng / Chủ đề')}")
        print(f"  Hợp kênh: {idea.get('Hợp kênh')} → {len(rows)} bài · Định dạng"
              + (f": {fmt}" if a.format else f" đoán: {fmt}")
              + f" · Trạng thái ý tưởng: {idea.get('Trạng thái ý tưởng', '')}")
        for r in rows:
            print("    " + json.dumps(r, ensure_ascii=False))
        # Chỉ nâng trạng thái; ý tưởng đã đi xa hơn (vd. "Đã gửi resources") thì giữ nguyên.
        if status_i is not None and idea.get("Trạng thái ý tưởng", "") in STATUS_UPGRADABLE:
            statuses.append({"cell": f"{q(IDEAS)}!{col_letter(status_i)}{idea_row_no}",
                             "current": idea.get("Trạng thái ý tưởng", ""), "value": "Đã đưa vào kế hoạch"})

    for s in skipped:
        print("BỎ QUA " + s)
    if not all_rows:
        raise Fail("không có bài nào để ghi.")

    last_row = data_rows[-1][0] if data_rows else 1
    start = last_row + 1
    end = start + len(all_rows) - 1
    # Dán liền từ cột A tới cột thường cuối cùng (trước các cột "(tự động)").
    width = max(i for i, h in enumerate(ph) if h and AUTO_MARK not in h) + 1
    last_col = col_letter(width - 1)
    tsv = ["\t".join(tsv_cell(r.get(ph[i], "")) for i in range(width)) for r in all_rows]
    plan_out = {
        "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id()}/edit",
        "check_above": {"cell": f"{q(PLAN)}!A{last_row}", "expect": data_rows[-1][1][0] if data_rows else ""},
        "paste_at": f"{q(PLAN)}!A{start}",
        "paste_range": f"{q(PLAN)}!A{start}:{last_col}{end}",
        "format_source": f"{q(PLAN)}!A{last_row}:{last_col}{last_row}",
        "auto_columns": [f"{col_letter(i)} {h}" for i, h in enumerate(ph) if AUTO_MARK in h],
        "tsv": "\n".join(tsv),
        "idea_status": statuses,
    }
    print("\nBROWSER_PLAN " + json.dumps(plan_out, ensure_ascii=False))


if __name__ == "__main__":
    main()
