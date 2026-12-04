# memy-skills

Bộ skill Claude Code cho kênh TikTok Mẹ Mỹ Mét Rưỡi:

| Skill | Việc |
|---|---|
| `memy-planning` | Đưa ý tưởng `Yxxx` từ tab *Kho ý tưởng* sang tab *Kế hoạch* của Google Sheet content |
| `memy-filter-resources` | Gắn mã ý tưởng `Yxxx` / `COMMON` cho clip, ảnh trong `raw-resources/` |
| `memy-editor` | Dựng bản nháp CapCut cho một ý tưởng `Yxxx` theo rule dựng video của kênh |

## Cài đặt

Chạy trong thư mục project của kênh:

```bash
npx skills add vinh19410/memy-skills
```

Chỉ cài một skill:

```bash
npx skills add vinh19410/memy-skills --skill memy-editor
```

Cập nhật bản mới:

```bash
npx skills update
```

## Cấu hình mỗi máy

Script đọc Google Sheet content qua biến môi trường `MEMY_SHEET_ID` (ID nằm giữa `/d/` và `/edit` trong link sheet).
Thêm vào `~/.zshrc`:

```bash
export MEMY_SHEET_ID="<ID Google Sheet Content Management>"
```

## Cần có trong project

Skill dựa vào các file của project kênh: `CLAUDE.md`, `rule-edit-video-capcut.md`, `rule-viet-kich-ban-tiktok.md`,
các thư mục video mẫu (`*/work/`), `raw-resources/`, `shared-resources/`.
Máy cần macOS, python3, ffmpeg, CapCut desktop và reelcrew (chép lời).
