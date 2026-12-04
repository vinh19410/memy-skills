# Rule edit video TikTok trên CapCut

> Nguồn: **DESIGN FORMULA** (Google Docs, slide Flora Academy) — ưu tiên cao nhất —
> và bản dựng mẫu `day-7-be-2th-di-sieu-thi-can-gi` (bản nháp CapCut `Day7_SieuThi_voice`).
> Ảnh cuộn có rule riêng: [rule-thiet-ke-anh-cuon-tiktok.md](rule-thiet-ke-anh-cuon-tiktok.md) — hai rule dùng chung danh xưng, tone màu, font.

## 0. Nguyên tắc chung
- Video là **nội dung cốt lõi** của kênh (tăng tính người, affiliate, nhận diện); ảnh cuộn chỉ xen kẽ.
- **Voice thật của mẹ + clip tự quay** là chính. Không dùng stock nếu đã có clip thật phù hợp.
- **Cắt bớt đoạn dư thừa và nối các đoạn thành một mạch** liền, không hụt ý, không nhảy cóc.
- **Ghép cảnh khớp với tiếng thu**: nói tới gì thì hình hiện cái đó.
- **Clip daily life không thu voice** (chốt 28/11/2026, Day 12 morning routine): đoạn mẹ nói tiếng Anh với con giữ **tiếng thật**,
  các cảnh khác **tập trung reaction của bé**, lời script chuyển thành khối chữ trắng; timeline cố định trong `SCENES` của
  `build_draft.py` (mẫu `morning-routine-em-be-3th/work/`). Thiếu clip cho một ý → mượn cảnh gần nhất, ghi rõ trong `script.md`.
- Danh xưng đồng nhất: tự xưng **"tui"**, gọi người xem **"mấy bà"**, bé tên **Leah**.
- Mọi thay đổi phải **giữ được để dựng lại**: chỉnh trong script (`work/*.py`), không sửa tay JSON bản nháp.
  Những bước chỉ làm được trong CapCut (làm mịn da, bộ lọc màu, giảm ồn) ghi rõ trong mục 4, bước 6.

## 1. Định dạng
| Mục | Giá trị |
|---|---|
| Khung | **9:16, 1080 × 1920** |
| Độ dài | **~55–65 s** (ngoại lệ người dùng chốt: `viem-da-co-dia` 29/11/2026 giữ hết lời của clip kể chuyện → ~80 s; cắt còn 59 s thì bị thiếu nội dung. Video kể chuyện dài khác: hỏi trước khi cắt mạnh) |
| Xuất video (CapCut) | **2K/4K, 60 fps, TẮT "AI HD" và HDR** |
| Ảnh bìa | **Khung 3:4, 1080 × 1440** (người dùng chốt 02/12/2026) = vùng giữa y 240–1680 của khung 9:16, đúng phần lưới profile TikTok hiển thị; script giữ thêm bản 9:16 `cover_916.jpg` |
| Ảnh 3:4 đưa vào video | scale **1.34** để phủ kín khung 9:16 |

## 2. Quay video (trước khi dựng)
- **Rõ**: lau camera trước khi quay; dùng **camera sau** của app Camera thường; lấy nét vào sản phẩm/bé.
- **Sáng**: tận dụng ánh sáng tự nhiên (mở cửa, quay ở ban công) hoặc dùng đèn quay.
- Cài đặt máy: Camera → Quay video → **1080p HD hoặc 4K @ 60 fps**; **tắt Video HDR** (làm da tối);
  bật **Lưới** + **Cân bằng** để canh góc; **hạn chế zoom quá 1×**.

## 3. Cấu trúc thư mục mỗi video
```
yNNN-<slug>/         # không đánh số Day N trên content (chốt 02/12/2026)
  script.md          # kịch bản voice, chia mốc thời gian
  resources/         # clip gốc .mp4, ảnh .jpg, audio.m4a (voice thu)
  work/              # mọi script + file trung gian
    fonts/  sfx/  transcript*/  voice_clean.wav  voice_map.json  cover.jpg
```
- Clip trong `resources/` gọi bằng **tag số** (vd. `"512"` = đuôi tên file trước `_458665…`).
- Bản nháp CapCut đặt tên `YNNN_<TênNgắn>_voice`, nằm ở
  `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`.

## 4. Kịch bản (`script.md`)
> Chọn dạng content (sharing / review / daily / interacting), gắn giỏ hay không, nguồn ý tưởng và khung theo từng dạng:
> [rule-viet-kich-ban-tiktok.md](rule-viet-kich-ban-tiktok.md). Mục này giữ khung chung + hook + từ cấm.

### Khung
**HOOK (0–5 s) → các Món/Ý đánh số (mỗi món 8–12 s) → CTA (cuối 4–5 s)**.
- Mỗi món: mở bằng **"Số X là …"** → lý do → **trải nghiệm cá nhân**. Từ khoá quan trọng **in đậm** (sẽ thành nhãn phụ).
- CTA: "**Lưu video lại** làm checklist" + "**comment**, tui gửi list đầy đủ" (kéo lưu + bình luận).

### Hook – đủ 3 lớp
- **Content hook (nội dung)**: cụ thể hoá lợi ích / nỗi đau bằng
  - **số liệu** (vd. 20 ml → 1 L sữa),
  - **hình ảnh** (vd. tủ sữa, tràn cúp, ướt áo),
  - **ngôn từ** gợi cảm giác (vd. rần rần, ào ào, căng tức);
  - và cho thấy **dễ làm được** ("chỉ cần 15 phút mỗi ngày", "làm trong 5 phút", "không tốn đồng nào").
- **Visual hook (hình ảnh)**: cảnh đầu là cảnh đẹp/lạ/đắt giá nhất, có chữ tiêu đề bật lên ngay.
- **Sound hook (âm thanh)**: câu nói đầu rõ, mạnh + 1 tiếng swish/click khi tiêu đề xuất hiện.

### Từ cấm TikTok (soát kịch bản, chữ trên video, caption)
| Nhóm | Ví dụ cấm | Thay bằng |
|---|---|---|
| Tuyệt đối, phóng đại | rẻ nhất, tốt nhất, top 1, hàng đầu, 100% tự nhiên, có 1 không 2, duy nhất, toàn quốc tin dùng | "tui thấy ổn", "hợp với nhà tui" |
| Cam kết | điều trị dứt điểm, trị nám, đặc trị, chữa trị, khỏi ngay, bảo hành trọn đời, hiệu quả 100%, không hiệu quả hoàn tiền | "hỗ trợ", "cải thiện" |
| Vi phạm ngầm | tăng cân, trị mụn, sáng da sau 7 ngày, vùng kín | cải thiện cân nặng, hỗ trợ cải thiện mụn, cải thiện làn da, "cô bé / bé mèo" |
| Khác | tên bộ phận nhạy cảm (mông, vú, ngực), body shaming, logo thương hiệu nổi tiếng (Lego → "xếp hình"), SĐT, địa chỉ, mã QR, mã vạch, nhắc nền tảng khác | bỏ / che / nói tránh |

> Lưu ý: chữ "MUST HAVE", "ĐẮC" … không cấm; chỉ tránh từ khẳng định tuyệt đối/cam kết.

## 5. Quy trình dựng (theo thứ tự)
1. **Transcript từng chữ** voice gốc (`resources/audio.m4a`) — giữ cả "ờ", "à" để cắt được (ElevenLabs Scribe → `transcript_*/audio.words.json`).
2. **Làm sạch voice** – `clean_voice.py`:
   - `DROP`: bỏ ùm ừ, chữ lặp, câu đọc hỏng, **đoạn dư thừa** (ghi chú lý do cho từng chỉ số); sau khi cắt, câu phải nối thành mạch tự nhiên.
   - Khoảng lặng tối đa: **giữa cụm 0.10 s, cuối câu 0.20 s, trước mỗi món 0.32 s**; đệm 0.04 s; fade 8 ms mỗi đoạn để không lụp bụp.
   - **Tốc độ giọng cố định 1.1×** (`TEMPO = 1.1`, không tự tính theo `TARGET`). Video dài quá ~65 s → **cắt thêm nội dung**, không tua nhanh hơn.
   - **Âm lượng giọng to, rõ**: chuẩn hoá loudness (≈ −14 LUFS, tương đương "đẩy âm lượng lên" trong CapCut), **giảm ồn** nền.
   - Xuất `voice_clean.wav` + `voice_map.json` (thời điểm mới của từng chữ). **Luôn nghe lại** trước bước sau.
3. **Dựng bản nháp** – `build_draft.py` (CapCut **phải đóng**):
   - Khuôn là bản nháp đã mở/lưu trong CapCut (vd. `HungVuong_5mon`), nhân bản segment rồi thay nội dung.
   - `SECTIONS`: mỗi cảnh = (chỉ số chữ mở cảnh, tag clip, giây vào clip, âm lượng gốc). Cảnh kéo tới chữ mở cảnh kế.
   - Cắt cảnh **sớm hơn chữ 0.12 s** (`LEAD`).
   - Sao lưu `root_meta_info.json` trước khi ghi.
4. **Tắt tiếng clip gốc** (volume 0) – chỉ giữ voice + SFX (`mute_video_audio.py` nếu cần sửa sau).
   **Ngoại lệ – đoạn mẹ nói tiếng Anh / tương tác với con** (chốt 25/11/2026): **dùng tiếng thật của clip, không đè voice over**.
   - Trong `clean_voice.py`: bỏ câu voice tự trích lại lời đó ("Good morning sunshine", "This is a moon"…), thêm
     `INSERTS = [(chữ đứng trước, tag clip, [(giây vào, giây ra)…], ghi chú)]` → voice dừng đúng khoảng đó.
     Nhiều khúc = cắt bỏ chỗ chờ bé trong clip; giữ tốc độ thật 1.0×; tính cả khúc chèn vào độ dài ~55–65 s.
   - `build_draft.py` đặt khúc clip lên track chính, tách tiếng ra `inserts/ins_<tag>.wav` (lọc ù, giảm ồn, chuẩn hoá
     −14 LUFS ngang voice), clip có phụ đề in sẵn → ẩn chữ của mình (`INSERT_NOTEXT`).
   - B-roll **tắt tiếng** phủ lên voice chỉ lấy **khúc mẹ không nói** (để không thấy miệng nói tiếng Anh mà nghe tiếng Việt).
   - `apply_finish.py` chỉ làm mịn da đoạn clip mẹ nói, không làm mịn khúc chèn (có mặt bé).
5. **Ảnh bìa** – chọn **1 scene highlight** (khoảnh khắc đẹp nhất video) → `make_cover.py` → `cover.jpg`
   (+ `cover_bg.jpg` không chữ) → `set_cover.py` gắn vào bản nháp; `cover_to_pptx.py` xuất bản có lớp để sửa trên Canva.
6. **Hoàn thiện trong CapCut** (theo đúng thông số). `apply_finish.py` tự áp **giảm ồn, cải thiện giọng nói, làm mịn da**
   (chỉ track mẹ nói, không áp B-roll có mặt bé) từ mẫu `finish_refs/refs.json`; chạy lại sau mỗi lần `build_draft.py`.
   Script cũng thêm **bộ lọc "Bữa nhẹ" (100)** + **lớp Điều chỉnh** (sáng +5 · tương phản −5 · điểm nhấn −10 · sắc nét 25), phủ toàn video.
   Còn làm tay: nhạc nền, chuyển cảnh, xem lại, xuất.
   - **Âm thanh** (chọn track voice): Giảm tiếng ồn **BẬT**, **Cải thiện giọng nói BẬT**, âm lượng đẩy lên nếu còn nhỏ (CapCut cho tới 1000).
   - **Làm mịn da** (chỉ clip có mặt người — mẹ/ba): Chỉnh sửa → Làm đẹp → Làm mịn:
     **Làm đều màu da 30 · Xoá vết thâm 30 · Làm mịn 30** + **Màu da: Trắng hồng, Độ ấm = Intensity = 50**.
     Không làm mịn mặt bé.
   - **Chỉnh màu** (áp toàn video, cùng một công thức cho mọi cảnh):
     **Bộ lọc "Bữa nhẹ"** + Tuỳ chỉnh **Độ sáng +5 · Tương phản −5 · Điểm nhấn −10** + **Làm sắc nét < 50**.
     Cảnh khác bối cảnh thì đổi bộ lọc theo bảng mục 7.
   - Nhạc nền (tuỳ chọn) → xem toàn bộ → xuất **2K/4K, 60 fps, tắt AI HD + HDR**.

## 6. Hình ảnh, nhịp cắt, hiệu ứng
- **Mỗi cảnh 2–7 s**, cảnh đổi theo **chữ trong voice**; hình **phải khớp lời** (nói "khăn sữa" thì thấy khăn sữa).
- Không cảnh nào đứng yên (keyframe zoom):
  - Cảnh thường: **đẩy chậm scale 1.00 → 1.07** suốt cảnh.
  - Cảnh đầu mỗi món (trừ hook): **punch-in 1.18 → 1.00 trong 0.35 s**, rồi đẩy nhẹ tới 1.05 — khớp tiếng swish.
- **Hiệu ứng chuyển cảnh: hạn chế, không lạm dụng.** Chỉ dùng khi **chuyển giữa 2 nội dung khác nhau** (vd. từ hook sang món 1, từ món cuối sang CTA).
  Kiểu được dùng: Vuốt sang trái, Kéo vào, So sánh, Bong bóng mờ, Mờ đen, Vo giấy, Sóng. Trong cùng một món: cắt thẳng.
- Clip không đủ dài cho cảnh → lùi điểm vào; không lặp một khúc quá 2 lần trong video.
- Ưu tiên khung có **mặt bé cười, miệng sạch, đủ sáng**; tránh khung mờ, rung, lộ thông tin cá nhân (SĐT, địa chỉ, mã QR).
- Hình phải khớp **trạng thái của bé** trong lời: nói "con tỉnh táo, vui vẻ" thì bé phải mở mắt/cười — không dùng khung
  bé ngậm ti giả, sắp ngủ, nằm quay mặt đi.
- Cảnh **lau / thay tã cho bé** (chốt 28/11/2026, `review-khan-abby`): **chỉ lấy thân trên của bé** (tay, áo, ngực),
  **không lấy thân dưới** (tã, mông, đùi). Clip có cả hai → phóng to giữ cửa sổ nửa trên (crop trong `SCENES` của `build_draft.py`);
  clip chỉ có thân dưới → thay bằng cảnh không có bé. Không dùng sticker để "chữa" cảnh thân dưới.
- Cảnh **lau / thay tã cho bé** (chốt 28/11/2026, `sharing-cach-lam-khan-uot`): **chỉ lấy thân trên của bé** (tay, áo, vai), không lấy
  thân dưới — phóng + dời khung giữ vùng trên (`CROP` trong `build_draft.py`); khúc chỉ có thân dưới thì thay bằng cảnh tay mẹ/đồ vật,
  không dùng sticker che.
- Cảnh **cho bé bú** hoặc lộ da nhạy cảm: **che bằng sticker** (hoa hồng 5 cánh `work/broll/sticker_flower.png`, nảy vào, trôi theo zoom ảnh) — cấu hình `STICKERS` trong `build_draft.py`.

### Ghép hiệu ứng chữ + âm thanh theo loại nội dung
| Loại nội dung | Hiệu ứng chữ xuất hiện | Âm thanh đi kèm |
|---|---|---|
| Tiêu đề / nội dung quan trọng / chuyển cảnh | Bật lên · Đường mòn · Phóng to | **Swish / click** |
| Liệt kê (từng món, từng ý) | Lật lên · Bước sang trái · Tiếp xúc trái/phải · Lên trên · Nảy vào | **Pac / pop** |
| Ý đúng / ý sai | — | **Correct / Wrong answer** |
| Liệt kê 1 câu nói / đoạn văn dài | Typing (gõ chữ) | **Typing on the keyboard** |

- **Mỗi video chỉ dùng 2–3 loại sound**, đúng nội dung (mẫu Day 7: swish đầu mục + pop khi bật nhãn).

## 7. Chỉnh màu – tham khảo bộ lọc
| Bộ lọc CapCut | Dùng cho |
|---|---|
| **Bữa nhẹ** (mặc định của kênh) | nấu ăn, ngoài trời, cảnh sinh hoạt |
| MUJI / Trong như pha lê | phòng ngủ, unbox, pha sữa |
| Ngà lạnh / Trắng băng | cảnh có người |
| Biển xanh | du lịch |
| Tươi mới | chill |

Tuỳ chỉnh thêm khi cần: Độ sáng tăng 5–20 · Tương phản giảm 5–15 · Bão hoà/Độ chói tăng-giảm tuỳ cảnh · Làm sắc nét < 50 · Điểm nhấn thường giảm · Vùng tối thường tăng.

## 8. Chữ trên video
**Tối đa 3 font** (chọn trong: **Anton, Montserrat, UTM Kabel**) và **tối đa 3 màu chữ**.
Chỉ dùng font **không chân, dễ đọc, Việt hoá chuẩn** — kiểm tra dấu tiếng Việt (ă â ê ô ơ ư đ + 5 dấu) không vỡ/lệch trước khi xuất.
Font sẵn trong CapCut cũng dùng được nếu cần thay: Montserrat, Coiny, Agbalumo, PlaypenSans.

> **Thứ bậc chữ (mọi loại clip, video lẫn ảnh bìa — người dùng chốt 26/11/2026):** chữ **to, quan trọng nằm TRÊN**;
> chữ **nhỏ, ít quan trọng nằm DƯỚI**. Không đặt dòng nhỏ phía trên chữ lớn.

### Clip sharing: chữ kiểu reel mẫu (chốt 25/11/2026, theo facebook.com/reel/2588154538333697)
Mẫu dựng: `noi-tieng-anh-em-be-2-thang/work/` — nội dung + mốc chữ ở `text_plan.py`, `make_text.py` vẽ PNG trong suốt
(Pillow, soát dấu tiếng Việt ngay trên ảnh), `build_draft.py` đặt PNG đúng tâm px + keyframe. Chữ là ảnh → sửa trong
`text_plan.py` rồi chạy lại `make_text.py` + `build_draft.py` + `apply_finish.py`, không sửa trong CapCut.

| Lớp | Kiểu | Vị trí (tâm, px/1920) | Hiệu ứng | Âm thanh |
|---|---|---|---|---|
| **Hook – chữ lớn** (ở TRÊN) | **Anton IN HOA, trắng** = thông tin chính, 1 dòng, tự co ≤ 960 px (~136–150 px); **câu dài (co < ~130 px) → tách 2 dòng** bằng `\n` trong `text_plan.py` (chốt 25/11/2026) | y 330 (2 dòng: y ≈ 400) | nảy lên đúng chữ được nói: 1.35 → 0.94 → 1.0 trong 0.24 s | swish |
| **Hook – dòng nhỏ** (ở DƯỚI) | Montserrat Regular, ghi thường, trắng, ~68 px = thông tin phụ | ngay dưới chữ lớn, cách ~0.3 cỡ chữ lớn (y ≈ 470; chữ lớn 2 dòng: y ≈ 610) | phóng to dần 0.05 → 1 trong 0.35 s từ chữ đầu | swish |
| **Nhãn đầu mục** ("CÁCH 1: …") | Montserrat Bold IN HOA **nâu đậm `#2B1A16`** ~70 px trên **mảnh giấy note** kem `#F5EEDC` (mép răng cưa, lỗ gáy sổ, bóng mờ) + **ghim** vàng góc trái + **bông hoa** trắng góc phải | y 430 | ghim + hoa hiện trước 0.1 s, rồi **gõ từng chữ** 0.05 s/ký tự (giấy dài ra theo chữ); giữ từ đầu mục tới từ khoá đầu tiên | **gõ phím** (`sfx/typing_<mục>.wav`, 0.4) |
| **Từ khoá** | **Anton IN HOA, trắng**, 1 dòng, tự co ≤ 960 px (~104–140 px), bóng mờ rất nhẹ | y 340 | **hiện thẳng** đúng chữ được nói, giữ tới từ khoá kế / hết mục | pop |

- Không viền; chỉ bóng mờ rất nhẹ (đen 28 %, blur) + lớp tối `shade_top.png` phía trên khung để đọc được trên nền sáng.
- Tối đa 2 lớp chữ cùng lúc (hook nhỏ + lớn; nhãn và từ khoá không chồng nhau). B-roll có chữ sẵn → ẩn chữ.
- Từ khoá ≤ 4–5 chữ, lấy từ lời đang nói; nhãn = "CÁCH N: <TÊN>" hoặc chủ đề chính ("MẸO TIẾNG ANH CHO BÉ").
- 3 loại sound: swish (đầu mục, hook) · pop (từ khoá) · gõ phím (nhãn).

### Clip review sản phẩm: nhãn khung trắng + từ khoá Anton (chốt 26/11/2026, theo mẫu tiktok.com/@flora.cocamommy/video/7709076624523758855)
Mẫu dựng: `review-tam-gung/work/` — nội dung + mốc chữ ở `text_plan.py`, `make_text.py` vẽ PNG (soát dấu trên `text/preview.jpg`),
`build_draft.py` đặt PNG đúng tâm px + keyframe; `render_preview.py <bản nháp>` render nhanh để soát hình–lời trước khi mở CapCut.

| Lớp | Kiểu | Vị trí (tâm, px/1920) | Hiệu ứng | Âm thanh |
|---|---|---|---|---|
| **Hook – chữ lớn** | Anton IN HOA trắng, 1 dòng, tự co ≤ 960 px (~150 px), bóng mờ nhẹ | y 330 | nảy 1.35 → 0.94 → 1.0 trong 0.24 s, **hiện ngay từ 0 s** | swish |
| **Hook – dòng nhỏ** | Montserrat ghi thường trắng ~64 px (câu hỏi của hook) | y 470 | **gõ từng chữ** 0.05 s/ký tự đúng chữ được nói | gõ phím |
| **Nhãn mục** ("CÁCH DÙNG", "THÀNH PHẦN"…) | Montserrat Bold IN HOA **đen `#111`** ~48 px trong **khung trắng** bo góc nhẹ (6 px), bóng mờ | y 235 | nảy vào 0.6 → 1.06 → 1.0 trong 0.22 s; **giữ suốt mục** | swish |
| **Từ khoá** | Anton IN HOA trắng, 1 dòng, tự co ≤ 940 px (~112 px), bóng mờ nhẹ | y 360 (ngay dưới nhãn) | hiện thẳng đúng chữ được nói, giữ tới từ khoá kế / hết mục (có thể tắt sớm) | pop |
| **Thẻ thông tin** (thành phần, công thức "1–2 nắp • 2 lít") | Montserrat Bold ghi thường đen ~40–44 px trong khung trắng bo 14 px | lưới 2 cột x 290/790, y 1120–1330; thẻ đơn y ≈ 1230 | nảy vào lần lượt đúng chữ được nói, giữ tới hết mục | pop |
| **Icon** (🦶) + **mũi tên giỏ hàng** | 🦶: Apple Color Emoji ~150 px; lúc CTA **chỉ hiện mũi tên** trắng nét tròn **dày, ~260 px, bóng đen mờ đậm** chỉ xuống trái, **không hiện icon giỏ hàng** (chốt 26/11/2026) | 🦶 gần vật được nói; mũi tên góc trái dưới x 210, y 1690 (không đè mặt) | nảy vào rồi nhịp 1.0 ↔ 1.10 mỗi 0.3 s | pop |
| **Dòng lưu ý nhỏ** ("*Chia sẻ cá nhân • …") | Montserrat Bold trắng ~30 px trên nền đen mờ 45 % bo góc, **mở đầu bằng dấu `*`** | **dưới cùng khung hình, y 1870** (người dùng chốt 26/11/2026 — ngoại lệ của quy tắc tránh dải dưới 20 %) | không | không |

- Tối đa 2 lớp chữ chính cùng lúc (nhãn + từ khoá); thẻ/icon/lưu ý nằm ở nửa dưới, không che mặt.
- Từ khoá lấy từ lời đang nói. **Tên thương hiệu chỉ hiện đúng lúc voice đọc tên** (vd. "CỐT GỪNG POZO KIDS" hiện ở chữ "Pozo"),
  không hiện trước khi nói tên (người dùng chốt 26/11/2026).
- Lớp tối `shade_top.png` phía trên khung suốt video. 3 loại sound: swish (hook, nhãn mục) · pop (từ khoá, thẻ, icon) · gõ phím (dòng nhỏ hook).
- Font: `fonts/Montserrat-Regular.ttf` thực chất là **Montserrat Alternates** (chữ IN HOA M/A/E kiểu cách) → chữ IN HOA dùng
  `Montserrat-Bold.otf`; Alternates chỉ dùng cho dòng ghi thường.
- B-roll là bản dựng cũ có phụ đề in sẵn → phóng 1.30× + đẩy khung xuống (đáy = 80 % chiều cao gốc) để giấu phụ đề,
  chỉ lấy khúc không có chữ to (dò điểm cắt bằng `reelcrew inspect <clip> --only cuts`).

### Clip khác (daily life…): khối chữ trắng (chốt 24/11/2026, theo video mẫu tiktok.com/@memymetruoi/video/7710346934917139733)
Mỗi lúc chỉ **1 khối chữ trắng** ở phía trên đầu người nói, gồm 2 phần trong cùng 1 lớp chữ:

| Phần | Nội dung | Font | Size (CapCut) | Kiểu |
|---|---|---|---|---|
| **Dòng chính** (trên) | nội dung quan trọng: tên mục, con số chính ("PHÒNG SANH GIA ĐÌNH", "30 CỦ ĐI SINH") | Montserrat Bold | **13** | **IN HOA**, ≤ 2 dòng |
| **Dòng phụ** (dưới) | chi tiết / trải nghiệm ("Dịch vụ lẻ số 1", "3,5 triệu / đêm") | Montserrat Bold (máy chưa có Montserrat Light/Regular) | **9** | **ghi thường** (viết hoa chữ đầu), 1 dòng |

- Màu **trắng `#FFFFFF`**, **không viền, không bóng** (người dùng chốt bỏ bóng đen 24/11/2026).
- Tường sau lưng sáng/trắng → đặt **lớp tối phía trên khung** (`work/broll/shade_top.png`: đen 42 % đều ở 0–22 % chiều cao,
  nhạt dần, hết ở 42 % — trước tóc người nói) dưới khối chữ, suốt lúc có chữ. Không thêm viền/bóng cho chữ.
- Vị trí: canh giữa, tâm khối `y = 0.70` khi dòng chính 1 dòng, hạ **0.07 cho mỗi dòng thêm**; rộng tối đa 0.90.
- Dòng chính giữ suốt mục; **dòng phụ đổi theo chữ đang nói** (cắt thẳng + tiếng pop). Dòng chính đổi hoặc khối hiện lại → nảy vào: scale 0.70 → 1.04 → 1.00 trong 0.22 s.
- B-roll đã có chữ sẵn (infographic, bảng giá…) → **ẩn khối chữ** trong lúc B-roll đó hiện.
- Cấu hình trong `build_draft.py`: `CAPTIONS`, `CAP_MAIN`, `CAP_SUB`, `CAP_Y`.

> Kiểu cũ (Day 7: tiêu đề Anton vàng `#FFD60A` / hồng `#FF4F8B` ở y 0.63 + nhãn Montserrat IN HOA viền đen ở y 0.36)
> không dùng trên video nữa; riêng tiêu đề Anton vàng – hồng còn dùng cho **ảnh bìa** (mục 10).

- Màu chữ trên video: **trắng** (+ nâu đậm trên nhãn giấy note của clip sharing); vàng – hồng chỉ dùng ở ảnh bìa clip daily life (mục 10).
- Tối đa **2 lớp chữ cùng lúc** (ngoại lệ: hiệu ứng chữ bay ở hook khi kịch bản yêu cầu).
- Dòng chính ≤ 6 chữ/dòng, dòng phụ ≤ 7 chữ; lấy từ chỗ in đậm trong `script.md`.
- Chữ không che mặt bé; tránh dải dưới cùng ~20 % (caption/nút TikTok) và cột phải (nút tim, bình luận).
- Soát **chính tả tiếng Việt** và **từ cấm** (mục 4).

## 9. Âm thanh
| Track | File | Âm lượng | Khi nào |
|---|---|---|---|
| Voice | `voice_clean.wav` (1.1×, đã chuẩn hoá + giảm ồn) | 1.0 (đẩy thêm trong CapCut nếu nhỏ) | từ 0 s |
| Swish | `sfx/whoosh_soft.wav` | **0.3** | đầu mỗi món / tiêu đề xuất hiện, sớm 0.08 s |
| Pop | `sfx/pop.wav` | **0.5** | mỗi lần bật nhãn liệt kê |
| (tuỳ chọn) Click / Correct / Wrong / Typing | — | 0.3–0.5 | theo bảng mục 6 — tổng **≤ 3 loại sound** |
| Nhạc nền (thêm trong CapCut) | nhạc trend, không lời hoặc lời nhẹ | **≤ 10 %**, không lấn voice | cả video |
| Tiếng clip gốc | — | **0** | — |
| Tiếng clip gốc ở khúc chèn (mẹ nói tiếng Anh với con) | `inserts/ins_<tag>.wav` (giảm ồn, −14 LUFS) | 1.0 | voice dừng đúng khúc đó (mục 5, bước 4) |

## 10. Ảnh bìa video
- Chọn **1 scene highlight** từ clip thật, đẩy ảnh xuống chừa chỗ tiêu đề; phần trên làm tối dần để chữ nổi.
- **Bìa KHÔNG để hình em bé** (người dùng chốt 28/11/2026, mọi loại clip): dùng cảnh mẹ/ba, tay mẹ, đồ vật trong clip; clip nào cũng
  dính bé thì cắt lấy vùng không có bé, phóng lên, phần dư phủ nền mờ (`no_baby()` trong `morning-routine-em-be-3th/work/make_cover.py`).
- **Font & cỡ chữ bìa — theo mẫu Canva "ẢNH BÌA CƠ BẢN"** (https://canva.link/v9kaxsn3h3y8csn, công thức Flora; người dùng chốt
  02/12/2026, áp **mọi bìa sharing + review**, cỡ cố định; thay mọi cỡ cũ ở dưới: 190 px, 140 px, "tự co", "≈ 0.42", dòng nhỏ IN HOA Bold):
  - Kích thước: **bìa video thiết kế trên khung 3:4, xuất 1080 × 1440** (chốt 02/12/2026; dựng trên 9:16 rồi cắt y 240–1680, `CROP34` trong `make_cover.py`); bìa ảnh cuộn 1500 × 2000 (3:4) → [rule ảnh cuộn](rule-thiet-ke-anh-cuon-tiktok.md) mục 7.
  - Đổi cỡ Canva sang px trên khung 1080 px: **px = cỡ Canva × 1,33** (Canva 100 ≈ 133 px, 70 ≈ 93 px, 45 ≈ 60 px).
  | Lớp | Font | Cỡ | Kiểu | Vị trí |
  |---|---|---|---|---|
  | **Chữ to** (thông tin chính) | **Anton** | **133 px** (Canva 100) cố định | IN HOA, **trắng**, 1 dòng, rộng ≤ 960 px | mép trên **y 300**, canh giữa |
  | **Chữ nhỏ** (thông tin phụ) | **Montserrat** thường (`fonts/Montserrat-Regular.ttf`) | **60 px** (Canva 45) cố định | **ghi thường** (như "Đắt có xứng đáng?" của mẫu), **trắng**, 1 dòng, ≤ 960 px | ngay dưới chữ to, cách **42 px** |
  - **Chỉ 2 lớp** (chữ to TRÊN, chữ nhỏ DƯỚI). Công thức Canva đủ 4 lớp *Montserrat 70 – ANTON IN HOA 100 – Anton thường 70 – Montserrat 40–50*
    có dòng Montserrat nằm trên chữ to → **không dùng** cho bìa video (giữ thứ bậc chữ to trên, người dùng chốt 02/12/2026).
  - **Toàn chữ trắng, không tô highlight** (ghi chú "highlight + màu trắng" của Flora: bìa video kênh chọn trắng hết như mẫu, 02/12/2026).
  - **Không co font cho vừa**: tràn 960 px → **rút gọn câu** (hỏi người dùng), không giảm cỡ, không tách dòng.
  - Vị trí dòng cố định theo chiều cao "ỄỊ" (không đo theo từng câu) → mọi bìa: chữ to y 300, khối chữ kết thúc y 593.
  - Không viền; bóng mờ nhẹ (đen ~30 %, blur 8); lớp tối mép trên ~78 % nhạt dần tới y 1000; ảnh người kéo lên sát dưới chữ, không đè mặt.
  - Cặp font Flora cho bìa: **Anton – Montserrat** (kênh dùng), DT Phudu – Mj Kobe, UTM Kabel – Mj Kobe (máy chưa có DT Phudu / Mj Kobe;
    muốn đổi cặp thì hỏi trước — rule mục 8 giới hạn Anton / Montserrat / UTM Kabel).
  - Code: `S_BIG` / `S_SMALL` + `BIG_PX = 133`, `SMALL_PX = 60`, `SMALL_GAP = 42` trong `make_cover.py` (mẫu `review-buzu/work/`); chữ tràn thì script báo lỗi.
  - Áp từ `review-buzu` (02/12/2026) cho bìa **mới**; bìa các video làm trước giữ nguyên (người dùng chốt 02/12/2026: chỉ sửa bìa `review-buzu`).
  - **Bìa 3 dòng** (người dùng chốt 02/12/2026, `review-buzu`): theo đúng mẫu Canva **70 – 100 – 70** = **93 – 133 – 93 px**, thứ tự
    **Montserrat ghi thường 93 px** (TRÊN) → **ANTON IN HOA 133 px** (GIỮA) → **Anton ghi thường 93 px** (DƯỚI), cách dòng 28 px, toàn chữ trắng.
    Ngoại lệ của "chữ to trên cùng": chữ to nằm giữa như mẫu Canva. Mẫu: "tui chốt chai này / RỬA BÌNH CHO CON / an toàn, thuần chay"
    (y 300 → 775). Dòng nào tràn 960 px thì đổi font Montserrat ↔ Anton cho dòng 93 px (Anton hẹp hơn) hoặc rút gọn, không co cỡ.
    Code: `TEXT_LINES = [(chữ, "mont"|"anton", px)…]` trong `review-buzu/work/make_cover.py`; để trống thì dùng bìa 2 lớp.
  - **Bìa kiểu lưới profile Flora** (người dùng chốt 02/12/2026 "học cách làm ảnh bìa này", áp cho `review-buzu`, **thay bìa 3 dòng 93–133–93 ở trên**):
    - **Chữ to Anton IN HOA trắng phóng cho rộng khoảng 900 px**, cỡ từ 133 đến 170 px. Nếu 1 dòng chỉ vừa dưới 133 px thì **tách 2 dòng**
      (như ô "PHÂN BIỆT / NGÀY ĐÊM" của mẫu); 2 dòng Anton để khít, khoảng cách dòng bằng chiều cao "ỄỊ" trừ 0,30 cỡ chữ.
    - **Dòng nhỏ Montserrat ghi thường, nét mảnh, 64 px, giãn chữ 0,08 em**, nằm sát trên và/hoặc dưới chữ to, cách 22 px.
    - **Có lớp tối nền như bìa cũ** (người dùng chốt 02/12/2026 sau khi so với bản không lớp tối của mẫu — chữ mảnh nổi rõ hơn): đen ~78 % ở mép trên
      **khung 3:4**, nhạt dần trong 1000 px, hết trước mặt người (`SHADE_MAX = 200`); thêm bóng chữ mờ (đen ~55 %, blur 8).
    - **Chữ sát mép trên khung 3:4**: dòng đầu cách mép trên khoảng 70 px (y 310 trên khung 9:16, `TEXT_TOP_Y`); ảnh người ngay dưới khối chữ, chữ không chạm tóc/mặt (`SHARING_SHIFT`).
    - Code: `TEXT_LINES` (px = `"fit"` cho dòng Anton) + `FIT_W, FIT_MIN, FIT_MAX, TRACK, LINE_GAP, SHADE_MAX` trong `review-buzu/work/make_cover.py`.
  - Bìa clip daily life (vàng – hồng) giữ kiểu riêng bên dưới.
- **Kiểu chữ bìa theo loại clip** (chốt 25/11/2026) — người dùng nói loại nào thì dùng kiểu đó; chưa rõ thì hỏi:
  | Loại clip | Chữ trên bìa |
  |---|---|
  | **Clip sharing** (chia sẻ kiến thức/kinh nghiệm, vd. `noi-tieng-anh-em-be-2-thang`) | **Chữ TRẮNG, đồng bộ chữ trong video** (hook kiểu reel mẫu, mục 8) |
  | **Clip review** sản phẩm (vd. `review-tam-gung`, mẫu Flora) | Như clip sharing: **chữ to Anton trắng ở trên + dòng nhỏ ở dưới**, cùng chữ hook trong video; cảnh = **ảnh chụp mẹ cầm sản phẩm** trong `shared-resources/` (chốt 28/11/2026, thay bản 26/11 không sản phẩm; `review-tam-gung`: ảnh `…830629…` mẹ cầm hộp Pozo, bộ ảnh mới 28/11), không hình em bé. Ảnh trong shared-resources có thể bị **lật gương** (chữ trên bao bì đọc ngược — bộ mới: ảnh Abby `…830665…` bị ngược, ảnh Pozo thì xuôi) → kiểm tra từng ảnh, ảnh ngược thì lật lại (`shared(tag, mirror=True)` trong `make_cover.py`) — **trừ khi người dùng chọn giữ ảnh gốc** (`review-khan-abby` 28/11/2026: ảnh `…830665…` để nguyên, không lật, chấp nhận chữ bịch đọc ngược); chưa rõ thì hỏi. **Chốt 29/11/2026: chữ 2 dòng Anton 190 px + dòng nhỏ, lớp tối mép trên nhạt dần + bóng chữ nhẹ (`make_cover.py … sharing`, xem dưới bảng).** **Từ 02/12/2026: font + cỡ chữ theo mục "Font & cỡ chữ bìa — theo mẫu Canva" ở trên** (các số 190/62 px bên dưới là lịch sử). Kiểu lưới profile đã thử 28/11 rồi bỏ, chỉ giữ để tham khảo: **tiêu đề Anton IN HOA trắng 1 dòng** (≤ 900 px) sát mép trên vùng 3:4 (y ≈ 262) + **dòng phụ Montserrat nhỏ** (≈ 0.40 cỡ tiêu đề) ngay dưới; **người + sản phẩm phóng to** (tóc sát dưới dòng phụ, mặt gần giữa ô) chiếm gần hết ô 3:4; **nền sáng tự nhiên**, chỉ phủ tối rất nhẹ sau chữ + bóng mờ chữ (`make_cover.py … grid`, cấu hình `GRID`) |
  | **Clip daily life** (đời thường, vd. Day 7 đi siêu thị) | Tiêu đề **vàng – hồng** Anton như bên dưới |
- **Bìa clip review – kiểu lưới profile**: thông số ở dòng *Clip review* trong bảng trên (tiêu đề ≤ 900 px ở y 262, dòng phụ ≈ 0.40,
  người + sản phẩm phóng to, chỉ phủ tối rất nhẹ sau chữ). Code mẫu: `make_grid` + `GRID` trong `review-khan-abby/work/make_cover.py`
  (`review-tam-gung` và `review-khan-abby` (29/11/2026: tiêu đề 190 px từ y 300, ảnh đẩy xuống 175 px, bỏ `CENTER`) **không dùng kiểu lưới**: người dùng chốt 28/11/2026 giữ **chữ 2 dòng Anton 190 px + dòng nhỏ Montserrat 62 px**
  (`make_cover.py me_hop sharing`), **đổ bóng như bìa mẫu Abby**: lớp tối đậm ~78 % ở mép trên nhạt dần tới y 1000 + bóng chữ nhẹ
  (bản thử bỏ lớp tối + bóng chữ đậm — `NO_SHADE` — đã bỏ). Không thu nhỏ ảnh (đã thử 0.85 cho hộp lọt trọn ô lưới, người dùng chọn giữ bản trước 29/11/2026 — chấp nhận đáy hộp hơi bị cắt trên lưới); video review khác chưa rõ thì hỏi). Soát bằng cách cắt thử vùng y 240–1680 xem như ô lưới.
- **Bìa clip sharing** (`make_cover.py … sharing`) — *font/cỡ chữ: theo mục "Font & cỡ chữ bìa — theo mẫu Canva" (02/12/2026); số cỡ trong đoạn này là bản cũ*: cùng chữ với **hook trong video** (mục 8, kiểu reel mẫu) nhưng
  **chữ to ở TRÊN, chữ nhỏ ở DƯỚI** (chốt 25/11/2026): **chữ lớn Anton IN HOA trắng = thông tin quan trọng** (tự co ≤ 960 px;
  câu dài thì tách **2–3 dòng**: xuống dòng bằng `\n` trong `VARIANTS`; 2 dòng mà co dưới 150 px (`MIN_BIG`) thì script tự chia đều
  thành 3 dòng; mẫu 150–176 px) → **dòng nhỏ Montserrat Regular ghi thường = thông tin phụ** (≈ 0.42 cỡ chữ lớn),
  cách chữ lớn ~0.30 cỡ chữ lớn; canh giữa, không viền, bóng mờ rất nhẹ. Nền phía trên làm tối đậm hơn (đen ~84 % ở mép trên,
  nhạt dần tới y 1150, để dòng nhỏ nằm dưới vẫn đọc được); ảnh **tự đẩy xuống theo chiều cao khối chữ** (`HAIR_TOP`,
  tối thiểu 470 px) để chữ không đè lên tóc/mặt bé.
- **Bìa clip daily life** — tiêu đề 2 dòng Anton, viền đen 8 px, canh giữa (chốt 24/11/2026, theo bìa Day 7):
  - **Dòng 1 vàng `#FFD60A` = dòng to nhất**: IN HOA, chủ đề chính (vd. "BÉ 2 THÁNG ĐI SIÊU THỊ"); cỡ tự co, rộng tối đa 960 px (Day 7: 114 px).
  - **Dòng 2 hồng `#FF4F8B` nhỏ hơn, ≈ 78 % cỡ dòng vàng**: câu hỏi/hook, viết thường hoa chữ đầu (vd. "Giỏ đồ của mẹ có gì?"); rộng tối đa 860 px.
  - **Hai dòng cách nhau ~34 px**, đo theo nét chữ thật (gồm cả dấu), không để dấu dính dòng trên.
- **Không dùng khung nhãn trắng** dưới tiêu đề (bỏ "5 MÓN TÂM ĐẮC" từ 24/11/2026).
- Mọi chữ nằm trong vùng 3:4 giữa khung (y 240–1680), không che mặt.

## Checklist trước khi xuất
- [ ] 9:16, dài ~55–65 s; xuất 2K/4K, 60 fps, tắt AI HD + HDR
- [ ] Hook ≤ 5 s đủ 3 lớp (nội dung cụ thể hoá + hình đẹp nhất + âm thanh); CTA lưu + comment
- [ ] Đã cắt đoạn dư thừa, câu nối thành mạch; cảnh ghép khớp tiếng thu
- [ ] Không có từ cấm TikTok trong voice, chữ, caption
- [ ] Voice sạch, **tốc độ 1.1×**, âm lượng to rõ, đã giảm ồn + cải thiện giọng nói
- [ ] Mọi cảnh có chuyển động; chuyển cảnh chỉ giữa 2 nội dung khác nhau, không lạm dụng
- [ ] ≤ 3 font (Anton / Montserrat / UTM Kabel); chữ trên video trắng, không viền (nâu đậm chỉ ở nhãn giấy note clip sharing; vàng – hồng chỉ ở ảnh bìa clip daily life); dấu tiếng Việt không lỗi
- [ ] Chữ đúng kiểu theo loại clip (mục 8): sharing → hook 2 lớp + nhãn giấy note gõ chữ + từ khoá Anton trắng; review → nhãn khung trắng chữ đen + từ khoá Anton trắng + thẻ thông tin; khác → khối chữ trắng (DÒNG CHÍNH trên + dòng phụ dưới, tâm y ≈ 0.70); không che mặt, tránh vùng nút TikTok
- [ ] Cảnh cho bé bú / lộ da nhạy cảm đã che bằng sticker
- [ ] 2–3 loại sound đúng nội dung; tiếng clip gốc = 0, trừ khúc chèn mẹ nói tiếng Anh với con (tiếng thật, voice dừng); nhạc nền ≤ 10 %
- [ ] Làm mịn da người lớn 30/30/30 + Trắng hồng 50; màu: Bữa nhẹ, sáng +5, tương phản −5, điểm nhấn −10, sắc nét < 50
- [ ] Ảnh bìa = 1 scene highlight **không có hình em bé**, đã gắn, **khung 3:4 (1080 × 1440)**, không khung nhãn; đúng kiểu theo loại clip: sharing/review → kiểu lưới profile Flora (mục 10): toàn chữ trắng, lớp tối ~78 % ở mép trên nhạt dần, chữ sát mép trên, **Anton IN HOA phóng rộng ~900 px (133–170 px)** + **Montserrat mảnh ghi thường 64 px**, daily life → dòng vàng to hơn dòng hồng, 2 dòng có khoảng cách
- [ ] Danh xưng "tui" – "mấy bà", thống nhất với ảnh cuộn
- [ ] Caption 1–2 dòng + 1 dòng hashtag (như rule ảnh cuộn)
