# Mẫu đã duyệt: Johnson's Cottontouch, kiểu @mesocyeudoi

Video mẫu: `Review Johnson Baby/Johnson-Cottontouch-review-mesoc.mp4`, 52 s, giọng chủ shop tự thu, đọc
nhanh x1.3. Dự án gốc để tra cú pháp: `~/reelcrew-projects/johnson-review-mesoc` (`story.json`,
`data/scene-map.json`, `data/facts.md`, `video/assets/media/clip-*.mp4`). Kịch bản đưa người dùng thu:
`Review Johnson Baby/script.md`.

## Giọng kênh (học từ @mesocyeudoi)

- Mẹ bỉm nói thật, xưng "tui", gọi "các bà"/"mấy bà", câu ngắn, cuối câu "nha", "nè", "ha".
- Hook dạng "Nhà có con … mà mua X, các bà soi kỹ N dòng này trên nhãn nha." Lời hứa đếm được (3 dòng) rồi
  giữ đúng: "Dòng thứ nhất / thứ hai / thứ ba". Check-story báo `ordinal-first` thì thêm `writingAllow`
  (`where` = cảnh soi nhãn, `why` = giọng thật đếm đúng như hook hứa), không viết lại.
- Mạch: hook + vì sao phải soi → con tui đang dùng chai này → soi nhãn từng dòng → kết cấu (thử trên tay)
  → cách dùng của tui → mẹo lần đầu → "tui để giỏ hàng rồi, các bà bấm xem thêm nha".
- Kịch bản ~190 âm tiết (khoảng 48 s đọc thường); đọc x1.3 còn ~46 s giọng.

## Kịch bản đưa thu (`script.md`)

Bảng thời gian | phần (hook, stakes, promise, beat, rehook, cta) | lời thoại; kèm 2 hook thay thế, caption có
hashtag (#mesoiky #mevabe …), và mục Facts có nguồn. Chấm bằng checker của `reelcrew skill video-script-writing`
(bản Johnson 100/100). Người dùng thu được phép nói khác chữ: lời trên hình và phụ đề theo lời **đã thu**, không
theo kịch bản.

## 7 cảnh (story.json storyboard)

| Cảnh | Loại | Lời đã thu (Johnson, rút gọn) | Chữ trên hình | Hình |
|---|---|---|---|---|
| s01-hook | `hook` | "…mua sữa dưỡng, các bà soi kỹ 3 dòng này trên nhãn giúp tui nha. Da con mỏng lắm…" | "Sữa dưỡng cho bé sơ sinh" · "soi kỹ *3 dòng* này nha!" · sub "Da con mỏng lắm" | clip hero (lật nhãn), `media.py --max-clip 12` |
| s02-intro | `label` | "Tui lấy chai này nè… con tui đang dùng, soi luôn cho mấy bà" | top hãng · title dòng sp · bottom loại · stamp "Bé nhà tui dùng" | `clip-last.jpg` |
| s03-ba-dong | `photo` no 1 | "Thứ nhất… bác sĩ nhi khoa. Dòng thứ 2, cái tem hồng… Dòng thứ 3, không thêm paraben…" | tag "Soi nhãn" · 3 ghi chú đánh số "1. …" `at` đúng chữ | ảnh cận nhãn trước, ảnh 2 (tem) vào ở `at: "tem"` |
| s04-ket-cau | `photo` no 2 | "Giờ tới cái kết cấu… bóp ra tay thấy mỏng nhẹ, xoa vài cái là thấm, không bết dính" | tag "Kết cấu" · Mỏng nhẹ / Xoa vài cái là thấm / Không bết dính | **clip** bóp ra cổ tay → **clip** xoa cho thấm ở `at: "xoa"` |
| s05-cach-dung | `howto`, `fullBleed: true` | "Tui tắm cho con xong, lau khô, xoa nhẹ… Trên nhãn ghi face và body…" | title "Cách dùng" · 3 bước Lau khô / Xoa nhẹ / Thoa cả mặt | **clip** hai tay xoa kem (`src` .mp4) |
| s06-meo | `tips`, `fullBleed: true` | "Lần đầu… thử ở tay chân con trước, cho chắc ăn nha" | title "Mẹo nhỏ" · checklist 2 mục | **clip** thoa chân bé (`photo` .mp4) |
| s07-offer | `offer`, script `outro: true` | "Chai 200ml này tui để ở giỏ hàng rồi, các bà bấm xem thêm nha" | price "200ml", unit "", per "Face & body", stamp "Soi kỹ", cta "Bấm giỏ hàng xem thêm" | ảnh sản phẩm đẹp nhất (`01-basket`) |

Ghi chú cú pháp:
- `at` là một chữ có trong lời **đã thu** của cảnh đó, viết đúng như token sau khi sửa (kể cả dấu phẩy:
  `"thấm,"`, `"paraben,"`). Chữ chưa tới thì ghi chú không hiện.
- Cảnh `photo`: `photos[i].src` nhận `.jpg` hoặc `.mp4`; `from` (giây trong clip, mặc định 0.8) cho clip.
- Ô giá `offer` ghi dung tích, không ghi giá. CTA ≤ 4 chữ ngắn để khỏi lấn vùng phải: "Bấm giỏ hàng xem thêm"
  (bỏ "nha" vì tràn).
- Stamp ≤ 3 từ ngắn.

## Bản đồ cảnh (`data/scene-map.json`) cho `own-voice.py`

```json
{"end": 67.85,
 "fix": {"11": "soi", "12": "kỹ", "47": "Johnson's", "48": "Cotton", "49": "Touch,", "176": "Trên", "177": "nhãn"},
 "scenes": [{"id": "s01-hook", "lines": [[0, 20], [21, 39]]},
            {"id": "s03-ba-dong", "lines": [[62, 71], [72, 95], [96, 103]]},
            {"id": "s04-ket-cau", "lines": [[123, 144], [145, 158]]},
            {"id": "s07-offer", "lines": [[214, 231]], "outro": true}]}
```

- `end`: whisper bịa câu ở cuối file ("Hãy subscribe cho kênh …"): cắt ở cuối câu CTA thật.
- Bản Aveeno: Scribe lộ 2 lần đọc vấp giữa cảnh ("…chai dạng--", "…chấm năm điểm trên--"); cắt khỏi file thu
  ra `raw/audio-clean.m4a` rồi mới làm scene-map. Đoạn "viêm da cơ địa… bác sĩ da liễu kê" bỏ ra ngoài mọi dải.
- Từ 104–122 là đoạn chủ shop đọc lại ("Giờ thì tới cái kết cấu…" nói 2 lần): bỏ ra ngoài mọi dải, lấy lần sau.
- `fix`: sửa chữ whisper nghe sai (xoay→soi, bường→bừa, Trinh diễn→Trên nhãn, cháy ăn→chắc ăn, dõi hàng→giỏ hàng,
  "tôi"→"tui" theo giọng kênh). Chữ đoán (như "Trên nhãn") phải báo người dùng nghe lại.
- In danh sách token có chỉ số: `python3 -c "import json;w=json.load(open('transcript/audio.words.json'))['words'];print(' '.join(f'{i}:{x[\"text\"]}' for i,x in enumerate(w)))"`.

## Clip thật (đã duyệt)

| Clip | Nguồn | Cắt | Dùng ở |
|---|---|---|---|
| `clip-squeeze.mp4` | clip thử trên tay (…735) | từ 12,5 s, 6 s | s04 ảnh 1 |
| `clip-rub.mp4` | cùng clip | từ 23 s, 8 s (từ 21,5 s chỉ thấy chấm kem, chưa xoa) | s04 ảnh 2 |
| `clip-hands.mp4` | clip hai tay cạnh chai (…725) | từ 30 s, 11 s | s05 |
| `clip-leg.mp4` | clip thoa chân bé (…769) | từ 6 s, 9 s | s06 |
| hero | clip lật nhãn (…645) | 44–56 s | s01 |

Không dùng: ảnh/khung bé ở trần lộ ngực (bản Johnson bỏ `03-baby-bottle` và `08-massage`), khung có tem vận đơn.
Bụng bé lộ một góc cạnh bỉm (clip thoa chân) thì được.

## Âm thanh và xuất (đã duyệt)

- Nhạc `music.py --synth` (~110 BPM), `arrange-music.py`; drop ở cảnh cách dùng (`anchors.s05-cach-dung.scene.beat`).
- Hiệu ứng (`sfx_needed.py --free`): swish vào s02; stamp s02 (`word` "dùng") và s07 (`word` "chai") `align: peak`;
  page đầu s03, s04, s05; pencil theo từng ghi chú s03 và mục checklist s06 (vol 0.35); chime ở "bấm".
- Trộn `--music-db -8` cho bản Johnson (nhạc thấp hơn giọng ~5 dB); bản Aveeno cần `-14`. Luôn đo `mix-balance.py`.
- `timeline.duration` 52 cho 46 s giọng x1.3.
- Xuất `--crf 23`: 52 s ra 16–19 MB (crf mặc định ra 35 MB, quá 30 MB không gửi qua SendUserFile được).
- Cảnh báo còn lại chấp nhận: `safe_zone_moving` ghi chú 3 lúc đang trượt vào (~22,7 s).

## facts.md mẫu

```
# Facts: <Tên sản phẩm>
- Tên: … — nhãn trước (ảnh 04-label)
- Dung tích: … — nhãn trước/sau
- "<câu trên nhãn>" (dịch) — nhãn trước
- Trải nghiệm (lời người dùng, không phải công dụng): … — clip thử trên tay
- Cách dùng thực tế: … — clip/ảnh
- Kêu gọi: đã gắn giỏ hàng; KHÔNG nêu giá
- Không nói: công dụng y tế (chữa hăm, trị chàm…)
```
