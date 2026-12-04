# CLAUDE.md — kênh TikTok mẹ bỉm (video + ảnh cuộn)

Luôn trả lời bằng tiếng Việt.

## BẮT BUỘC đọc rule trước khi làm
- **Dựng / edit / thiết kế video** (kịch bản, cắt voice, bản nháp CapCut, chữ, SFX, hiệu ứng, màu, ảnh bìa video):
  đọc và làm đúng @rule-edit-video-capcut.md
- **Viết kịch bản / chọn ý tưởng** (dạng sharing · review · daily · interacting, tỉ lệ đăng, gắn giỏ hay không, nguồn ý tưởng):
  đọc và làm đúng @rule-viet-kich-ban-tiktok.md
- **Ảnh cuộn TikTok** (carousel 3:4, Canva, ảnh AI): đọc và làm đúng @rule-thiet-ke-anh-cuon-tiktok.md
- **Chiến lược / nội dung marketing** (định vị 3 kênh, đối tượng, mục tiêu, ràng buộc thương hiệu): đọc @docs/marketing-context.md
- Rule video dựa trên tài liệu **DESIGN FORMULA** (Google Docs của người dùng). Nếu rule mâu thuẫn với bản dựng cũ
  (vd. Day 7 tua giọng 1.355×), **làm theo rule**.
- Viết kịch bản: soát **hook 3 lớp** và **bảng từ cấm TikTok** (mục 4 rule video) trước khi đưa người dùng duyệt.
- Khi xong một video, **chạy hết mục "Checklist trước khi xuất"** của rule video và báo kết quả từng ý
  (đạt / chưa đạt + lý do). Những ý phải làm tay trong CapCut (làm mịn da, chỉnh màu, giảm ồn, xuất 60 fps)
  thì liệt kê thành danh sách việc cho người dùng.
- Muốn làm khác rule (font, màu, vị trí chữ, âm lượng, tốc độ giọng, độ dài…) → **hỏi trước**, không tự đổi.
  Khi người dùng chốt cách mới, **cập nhật luôn file rule** để lần sau bám theo.

## Cách làm một video mới
1. Tạo thư mục `yNNN-<slug>/` (hoặc `<slug>/`, không đánh số `day-N` trên content — chốt 02/12/2026) với `script.md`, `resources/`, `work/` (mục 3 của rule video).
2. Tái sử dụng script của video gần nhất làm mẫu: copy `day-7-be-2th-di-sieu-thi-can-gi/work/*.py`,
   `fonts/`, `sfx/` sang `work/` mới rồi chỉ sửa phần cấu hình (`DROP`, `SECTIONS`, `LABEL_AT`, `TITLES`, tên bản nháp).
   `clean_voice.py` đã theo rule (tốc độ 1.1× cố định, giảm ồn, chuẩn hoá −14 LUFS); nếu nó báo `!! DÀI … > 65s`
   thì thêm chữ/câu dư vào `DROP`, không tăng `TEMPO`. Chạy `python3 clean_voice.py <thư_mục_ra>` để thử mà không đè file cũ.
3. Thứ tự: transcript → `clean_voice.py` → nghe lại → `build_draft.py` → chọn scene highlight → `make_cover.py`
   → `set_cover.py` → `apply_finish.py` (giảm ồn + cải thiện giọng + làm mịn da + bộ lọc Bữa nhẹ + lớp Điều chỉnh theo rule; chạy lại **mỗi lần** dựng lại
   bản nháp, vì `build_draft.py` xoá hết chỉnh tay) → phần còn lại làm tay trong CapCut (mục 5, bước 6 của rule video).
   Mẫu JSON CapCut nằm ở `30-cu-di-sinh-hung-vuong-dang-khong/work/finish_refs/` — copy cùng `apply_finish.py` sang video mới.

## Lưu ý kỹ thuật
- Mọi script ghi vào bản nháp CapCut chỉ chạy khi **CapCut đang đóng** (CapCut ghi đè `root_meta_info.json` khi thoát).
- Không sửa tay `draft_info.json`; sửa trong script rồi dựng lại.
- Bản nháp nằm ở `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`; không xoá bản nháp khuôn (`HungVuong_5mon`).
- File trung gian để trong `work/`; không động vào `resources/` (clip gốc).
