---
name: memy-review
description: "Làm video review một sản phẩm mẹ & bé cho kênh TikTok Mẹ Mỹ Soi Kỹ theo khuôn Johnson's Cottontouch kiểu @mesocyeudoi đã duyệt: viết kịch bản soi nhãn để chủ shop tự thu giọng, rồi dựng bằng reelcrew product-video farm-market (style fresh) với giọng thu đó đọc nhanh x1.3, ảnh full khung, clip thoa thật, khoảng 52 giây, kết bằng giỏ hàng không ghi giá. Use when the user runs /memy-review with a product folder or says \"làm video review sản phẩm này giống video Johnson\", \"review Aveeno như mẫu\", \"làm thêm video review kiểu Mẹ Mỹ Soi Kỹ\", \"dựng video từ file thu âm của tui\". Not for dựng bản nháp CapCut từ mã ý tưởng Yxxx (memy-editor), gắn mã ý tưởng cho resource (memy-filter-resources), lên kế hoạch (memy-planning), or a video in another look (reelcrew-product-video directly)."
argument-hint: "<thư mục sản phẩm trong Mẹ Mỹ Soi Kỹ, vd. \"Review Aveeno\"> [--speed 1.3]"
compatibility: "macOS, reelcrew CLI với gói product-video và video-script-writing, ffmpeg"
metadata:
  version: "2.1.0"
---

# Memy Review

Làm một video review TikTok dọc 9:16 cho một sản phẩm, giống khuôn đã duyệt
`Review Johnson Baby/Johnson-Cottontouch-review-mesoc.mp4`: giọng thật của chủ shop, ảnh và clip thật full khung,
chữ soi nhãn, kết giỏ hàng. Chỉ thay sản phẩm, lời và hình. Trả lời người dùng bằng tiếng Việt.

`<skill-dir>` là thư mục skill này. Thư mục kênh (nơi có các thư mục `Review …`) là thư mục làm việc.
Đọc `references/kich-ban-mau.md` trước khi viết kịch bản hay story.json.

```bash
SK=$HOME/.reelcrew/packs/product-video/current/skills/product-video/shared/scripts/motion
SH=$HOME/.reelcrew/packs/product-video/current/skills/product-video/shared/scripts
P=$HOME/reelcrew-projects/<slug-san-pham>
```

## Hai giai đoạn

**A. Chưa có file thu âm** trong thư mục sản phẩm (`audio.m4a` hay file âm thanh khác): viết kịch bản rồi dừng.
- Chạy `reelcrew skill video-script-writing`, làm theo nó, lấy giọng kênh @mesocyeudoi trong `kich-ban-mau.md`
  (hook soi N dòng trên nhãn, "tui"/"các bà", khoảng 190 âm tiết). Chấm bằng checker của nó đến khi đạt.
- Viết `data/facts.md` trước: chỉ điều đọc được trên nhãn hoặc thấy trong clip, ghi nguồn. Không giá, không công
  dụng y tế (chữa hăm, trị chàm…).
- Lưu `<thư mục sản phẩm>/script.md` (định dạng .md, bảng thời gian | phần | lời; hook thay thế; caption;
  facts). Nhờ người dùng đọc thu theo kịch bản, lưu vào thư mục sản phẩm, rồi gọi lại.

**B. Đã có file thu âm**: dựng video. Giọng thu là giọng duy nhất; không gọi TTS.

## Lựa chọn đã chốt (không hỏi lại)

| Mục | Giá trị |
|---|---|
| Nền | `reelcrew skill product-video`, look `farm-market`, style `fresh`, vi, 9:16, `--brand <skill-dir>/assets/brand.json`. Làm theo các bước của nó, trừ những khác biệt ở đây |
| Giọng | file thu của chủ shop, `--speed 1.3` (`own-voice.py`); phụ đề theo lời đã thu |
| Hình | ảnh **full khung** (không đóng thẻ nhỏ); cảnh có thao tác thoa/bóp/xoa dùng **clip thật** `.mp4`, không thay bằng ảnh tĩnh |
| Cảnh | 7 cảnh: hook, label, photo soi nhãn, photo kết cấu, howto `fullBleed`, tips `fullBleed`, offer |
| Kết | `offer` ghi dung tích, CTA "Bấm giỏ hàng xem thêm", **không ghi giá** |
| Nhạc | `music.py --synth --drop-scene s05-cach-dung`; trộn bắt đầu `--music-db -8`, chỉnh theo `mix-balance.py` |
| Xuất | `deliver --crf 23` (dưới 30 MB); `<Tên>-review-mesoc.mp4` và `-sheet.jpg` vào thư mục sản phẩm |

Chỉ hỏi khi thiếu thư mục sản phẩm, hoặc sản phẩm khác hẳn nhóm mẹ & bé. Lời người dùng trong prompt (tốc độ, giá,
cảnh) ghi đè bảng trên cho video đó.

## Giai đoạn B: các điểm khác product-video

1. **Tư liệu**: làm tờ xem nhanh ảnh/clip bằng ffmpeg `tile`, chép ảnh đã chọn vào `$P/raw/` tên `01-…jpg`, clip hero
   vào `$P/raw/hero.mp4`. `media.py $P $P/raw --clip hero.mp4 --from <s> --to <s> --max-clip 12` (chỉ tên file, không
   đường dẫn; thiếu `--max-clip` thì hero bị cắt còn 8 s và cảnh hook trống nền).
2. **Loại hình**: bỏ mọi ảnh/khung bé ở trần lộ ngực, tem vận đơn, mã QR, số điện thoại, địa chỉ. Xem khung thật trước
   khi chọn, kể cả khung giữa clip.
3. **Clip thật** cho mỗi cảnh nói về thao tác (bóp ra tay, xoa thấm, thoa cho bé): tìm đoạn có chuyển động bằng
   `ffmpeg -ss <s> -t 10 -vf "fps=1,scale=240:-1,tile=5x2"`, rồi cắt:
   `ffmpeg -ss <s> -i <clip> -t <dài> -an -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart $P/video/assets/media/clip-<tên>.mp4`.
   Clip dài hơn cảnh 2–3 s. Gán `.mp4` vào `photos[].src`, `howto.src` hoặc `tips.photo`.
   Cảnh `photo` chỉ hiện **một** `.mp4`: clip thứ hai trong cùng cảnh không bao giờ hiện (runtime `page.js`
   xoá `visibility` mà GSAP đặt). Cần hai đoạn thì ghép sẵn thành một clip bằng ffmpeg `xfade`, mốc chuyển
   ~0,3 s trước câu nói tới đoạn sau (giây trong cảnh, đọc ở `video/timing.js`). Giọng đổi làm lệch mốc thì cắt
   bớt đầu clip đã ghép (`-ss`) thay vì ghép lại.
4. **Giọng: không ghép lần đọc vấp nào vào video.** Phiên âm bằng ElevenLabs Scribe (trả phí theo phút, key đã cài
   trong reelcrew; chưa cài thì báo người dùng, đừng lùi về Whisper mà không nói):
   `reelcrew transcribe "<file thu>" --out-dir $P/transcript --lang vi --adapter elevenlabs --terms "<tên hãng>,<thành phần>"`.
   Whisper (adapter mặc định) "làm mượt" chỗ vấp: câu bỏ dở và lần đọc lại bị gộp thành một chữ kéo dài
   (bản Aveeno: "dạng" 2,7 s, "sẽ" 4,2 s), nên scene-map theo Whisper vẫn chứa đoạn hỏng. Scribe ghi đúng chữ và
   đánh `--` ở câu bỏ dở. Rà toàn bộ token: `--`, câu/cụm lặp lại, chữ dài > 0,6 s, khoảng lặng giữa câu.
   Lần đọc hỏng nằm **giữa** một cảnh (own-voice bắt mỗi cảnh là một đoạn tiếng liền) thì cắt nó khỏi file thu bằng
   ffmpeg `atrim` + `concat` (fade 30 ms) ra `$P/raw/audio-clean.m4a`, giữ lần đọc sau, rồi phiên âm lại bản sạch;
   lần đọc hỏng nằm giữa hai cảnh thì chỉ cần bỏ dải token. Viết `$P/data/scene-map.json` theo chỉ số của bản đã
   phiên âm (sửa chữ, "tôi"→"tui", cắt đoạn công dụng y tế/bác sĩ kê đơn — người dùng đã chốt bỏ). Rồi
   `python3 <skill-dir>/scripts/own-voice.py $P --audio "<file thu sạch>" --map $P/data/scene-map.json --speed 1.3 --title "…"`.
   Câu > 25 từ thì `check-story.py` báo lỗi: tách dải đó làm hai.
5. **story.json**: viết storyboard và cues theo 7 cảnh mẫu, `at` là token đã sửa của lời thu. Rồi
   `python3 <skill-dir>/scripts/apply-memy.py $P --duration <giây>` (vá cảnh để nhận clip và `fullBleed`, CSS full
   khung, âm lượng cue). Chạy lại sau mỗi lần viết lại cues. Rồi `check-story.py`.
6. **Nhạc và timeline**: `music.py $P --synth --drop-scene s05-cach-dung && arrange-music.py $P && build-timeline.py $P`.
   Báo "voice ends after duration" thì tăng `--duration` (giọng x1.3 + ~9 s: 44 s cần 53). Đổi giọng hay duration
   thì xoá `timeline.anchors` và `timeline.drops` cũ trong story.json trước (mốc beat cũ theo BPM cũ làm lệch giọng),
   để `--drop-scene` đặt lại.
7. **Xem trước**: `reelcrew render video/index.html --stills <các giây giữa cảnh> --out-dir renders/stills` và mở ra
   xem: ảnh full khung, ghi chú không đè phụ đề, clip đổi khung giữa hai mốc gần nhau (không đứng hình).
8. **Render, trộn, xuất**: `reelcrew render video/index.html --fps 30 --workers 3 --out renders/video-only.mp4 --force`;
   `reelcrew mix --from-timeline data/mix-timeline.json --values video/style.json --root $P --out audio/final-mix.wav --force --music-db -8 --stems audio/stems`
   rồi `reelcrew python $SK/mix-balance.py $P` (cần `--stems`); lệch mục tiêu 5 dB quá ~2 dB thì trộn lại với
   `--music-db` khác (Aveeno cần -14);
   `reelcrew deliver renders/video-only.mp4 --audio audio/final-mix.wav --out renders/<slug>.mp4 --sheet renders/<slug>-sheet.jpg --values video/style.json --check --page video/index.html --root $P --force --crf 23`.
   Render + deliver có thể quá 10 phút: chạy nền. Chép video và tờ xem nhanh vào thư mục sản phẩm.
9. **Nghe lại giọng trong video đã xuất**: `reelcrew transcribe renders/<slug>.mp4 --adapter whisper` (miễn phí) và
   đọc liền một lượt: không còn câu lặp hay câu bỏ dở.

## Lỗi đã gặp

- Sửa tay story.json xong mà chạy lại script dựng sẽ mất sửa: mọi thay đổi storyboard ghi vào story.json rồi chạy
  `apply-memy.py` và `build-timeline.py`, không giữ storyboard trong script riêng.
- Ghi chú thứ 3 đè phụ đề khi ảnh full khung: CSS của skill đã nâng tag/ghi chú; không dùng `captions.dy`.
- CTA hay stamp dài tràn vùng phải: CTA ≤ 4 chữ, stamp ≤ 3 từ.
- Mức nhạc tuỳ file thu: `-8` hợp bản Johnson nhưng to hơn mục tiêu 6 dB ở bản Aveeno; luôn đo `mix-balance.py`.
- Bản Aveeno đầu tiên ghép dính 2 lần đọc vấp vì chỉ dùng Whisper; người dùng phải chỉ ra. Xem bước 4.
- Whisper nghe sai tên và từ địa phương; chữ nào còn đoán (cả sau Scribe) thì báo người dùng nghe lại mốc giây đó.
- `apply-memy.py` báo "anchor found 0 times": reelcrew đã đổi `farm-scenes.js`. Đối chiếu với
  `~/reelcrew-projects/johnson-review-mesoc/video/scenes/farm-scenes.js` và vá tay, rồi báo người dùng.

## Done when (xong khi)

- `deliver --check` không còn fail; cảnh báo `safe_zone_moving` lúc chữ đang trượt vào chấp nhận được.
- Giọng trong video không còn lần đọc vấp, câu bỏ dở hay câu lặp (đã phiên âm lại video xuất ra để xác nhận).
- Video 1080×1920, ~52 s, -14 LUFS, dưới 30 MB, cảnh thao tác chạy clip thật (đã lấy mẫu khung xác nhận), không có
  khung bé lộ ngực.
- Báo người dùng: đường dẫn, độ dài, dung lượng, các điểm đã nói (từ facts.md), kết quả kiểm tra, các lần đọc
  vấp đã cắt (mốc giây trong file thu), chữ đã đoán cần nghe lại, đã xem trọn video hay mới lấy mẫu khung. Gửi video bằng SendUserFile.

## Tài nguyên

- `references/kich-ban-mau.md`: giọng kênh, 7 cảnh, scene-map mẫu, clip đã cắt, âm thanh, facts.md mẫu.
- `scripts/own-voice.py`: giọng thu → `audio/vo/takes/*.wav` + `scenes.json` + `script.scenes`.
- `scripts/apply-memy.py`: vá cảnh (clip `.mp4`, `fullBleed`), CSS full khung, duration, âm lượng cue.
- `assets/brand.json`, `assets/fresh-overrides.css`.
- `scripts/make-cover.py` + `assets/cover.html`: ảnh bìa 1080×1920 (chỉ khi người dùng xin bìa; khuôn mesoc không dùng).
- Dự án gốc: `~/reelcrew-projects/johnson-review-mesoc`.
