# memy-skills

Bộ skill Claude Code cho kênh TikTok **Mẹ Mỹ Mét Rưỡi**: từ ý tưởng trong Google Sheet tới bản nháp CapCut.

| Skill | Việc | Gọi thế nào |
|---|---|---|
| `memy-planning` | Đưa ý tưởng `Yxxx` từ tab *Kho ý tưởng* sang tab *Kế hoạch* của Google Sheet content | `/memy-planning Y011` |
| `memy-filter-resources` | Gắn mã ý tưởng `Yxxx` / `COMMON` cho clip, ảnh trong `raw-resources/` | `/memy-filter-resources Y011 Y014` |
| `memy-editor` | Dựng bản nháp CapCut cho một ý tưởng `Yxxx` theo rule dựng video của kênh | `/memy-editor Y014` |

Thứ tự dùng cho một video: **planning → filter-resources → editor**.

## Rule của kênh

Thư mục [`rules/`](rules/) chứa bản sao `CLAUDE.md` và các rule mà skill làm theo:

| File | Nội dung |
|---|---|
| [`CLAUDE.md`](rules/CLAUDE.md) | Hướng dẫn chung của project: rule nào đọc khi nào, các bước làm một video mới, lưu ý kỹ thuật |
| [`rule-edit-video-capcut.md`](rules/rule-edit-video-capcut.md) | Dựng video: định dạng, cắt voice, chữ, âm thanh, màu, ảnh bìa, checklist xuất |
| [`rule-viet-kich-ban-tiktok.md`](rules/rule-viet-kich-ban-tiktok.md) | Viết kịch bản: 4 dạng content, tỉ lệ đăng, gắn giỏ, nguồn ý tưởng |
| [`rule-thiet-ke-anh-cuon-tiktok.md`](rules/rule-thiet-ke-anh-cuon-tiktok.md) | Thiết kế ảnh cuộn TikTok 3:4 bằng Canva và AI |

Skill đọc rule ở **thư mục gốc của project kênh**, không đọc trong repo này. Máy mới chưa có rule thì chép vào project:

```bash
git clone https://github.com/vinh19410/memy-skills /tmp/memy-skills
cp /tmp/memy-skills/rules/*.md <thư mục project kênh>/
```

Bản gốc nằm trong project kênh; sửa rule ở đó rồi chép lại vào `rules/` của repo.

## 1. Chuẩn bị máy

- macOS, `python3`, `ffmpeg`, Node.js (để chạy `npx`).
- **Claude Code** đã đăng nhập.
- **CapCut desktop** (memy-editor ghi bản nháp vào `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`).
- **reelcrew** để chép lời voice/clip (memy-filter-resources, memy-editor).
- **Claude in Chrome**, đăng nhập Google có quyền sửa sheet content (memy-planning ghi sheet qua trình duyệt).
- **Thư mục project kênh** đã có trên máy, gồm `CLAUDE.md`, `rule-edit-video-capcut.md`, `rule-viet-kich-ban-tiktok.md`,
  các thư mục video mẫu (`*/work/`), `raw-resources/`, `shared-resources/`. Skill đọc rule và chép script mẫu từ đây.

## 2. Cài skill

Có hai kiểu, chọn một.

**a) Cài global** — một lần cho cả máy, skill nằm ở `~/.claude/skills/`:

```bash
npx skills add vinh19410/memy-skills -g -a claude-code -y
```

**b) Cài trong project** — skill nằm ở `.claude/skills/` của project. Chạy trong thư mục project kênh:

```bash
cd <thư mục project kênh>
npx skills add vinh19410/memy-skills -a claude-code -y
```

Chỉ cài một skill thì thêm `--skill <tên>`, vd.:

```bash
npx skills add vinh19410/memy-skills -g -a claude-code -y --skill memy-editor
```

Kiểm tra đã cài:

```bash
npx skills list -g
```

(bỏ `-g` nếu cài trong project). Trong Claude Code gõ `/memy` sẽ thấy 3 skill gợi ý.

## 3. Cấu hình biến môi trường

Thêm vào `~/.zshrc`, rồi mở terminal mới (hoặc `source ~/.zshrc`):

```bash
# bắt buộc: ID Google Sheet Content Management (đoạn giữa /d/ và /edit trong link sheet)
export MEMY_SHEET_ID="<ID sheet>"
# tuỳ chọn: đường dẫn thư mục project kênh, dùng khi KHÔNG mở Claude Code ngay trong thư mục đó
export MEMY_PROJECT_DIR="$HOME/<đường dẫn tới project kênh>"
```

Script tìm project kênh theo thứ tự: `MEMY_PROJECT_DIR` → thư mục đang mở Claude Code (hoặc thư mục cha của nó)
có `rule-edit-video-capcut.md` → nơi đặt skill (khi cài trong project).

## 4. Dùng

Mở Claude Code **trong thư mục project kênh**:

```bash
cd <thư mục project kênh>
claude
```

Rồi gọi skill bằng lệnh `/` hoặc nói tự nhiên:

1. **Lên kế hoạch** — `/memy-planning Y011` hoặc "đưa Y011 vào kế hoạch".
   Skill dựng dòng mới (mã bài `Bxxx`, kênh, cross-promo) rồi ghi vào tab *Kế hoạch* qua Chrome.
2. **Lọc resource** — chép clip/ảnh từ điện thoại vào `raw-resources/`, rồi `/memy-filter-resources Y011 Y014`.
   Skill xem từng file, đề xuất mã, **xem trước** rồi mới đổi tên (hoàn tác được bằng `--undo`).
3. **Dựng video** — `/memy-editor Y014`. Nên nói luôn dạng và định dạng, vd.:
   `/memy-editor Y014 --kind sharing --format talk`
   - `--kind`: `sharing` · `review` · `daily` · `interacting`
   - `--format`: `voiceover` (voice thu riêng + B-roll) · `talk` (ghép take mẹ nói trước camera) · `novoice` (tiếng thật + chữ)

   Thiếu một trong hai thì skill sẽ hỏi lại. Skill tạo thư mục video (`script.md`, `resources/`, `work/`),
   dựng bản nháp CapCut, tự soát chữ đè/hình–lời rồi đưa bạn duyệt.
   **Đóng CapCut trước khi skill ghi bản nháp**; xong mở CapCut làm nốt phần tay (nhạc nền, xem lại, xuất).

## 5. Cập nhật, gỡ

```bash
npx skills update -g          # cập nhật bản global (bỏ -g nếu cài trong project)
npx skills remove -g memy-editor memy-filter-resources memy-planning   # gỡ
```

## 6. Lỗi thường gặp

| Thông báo | Cách sửa |
|---|---|
| `chưa đặt biến môi trường MEMY_SHEET_ID` | Làm mục 3, mở terminal mới rồi mở lại Claude Code |
| `không thấy rule-edit-video-capcut.md ở …` | Mở Claude Code trong thư mục project kênh, hoặc đặt `MEMY_PROJECT_DIR` |
| Không đọc được sheet | Sheet phải cho phép xem bằng link (script tải bản CSV); kiểm tra lại ID |
| Gõ `/memy` không thấy skill | Chạy `npx skills list -g` xem đã cài chưa; khởi động lại Claude Code |
| Bản nháp không hiện / bị mất chỉnh sửa | CapCut đang mở khi skill ghi — đóng CapCut rồi chạy lại bước dựng |
