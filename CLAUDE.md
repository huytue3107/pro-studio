# CLAUDE.md — Quy tắc sản xuất Video / Animation / Motion Graphic

Workspace: **Pro Studio** (SideAgency). Quy trình chi tiết từng bước nằm ở [AGENTS.md](./AGENTS.md). File này là **luật cứng**: luôn tuân thủ.

## Cấu trúc workspace
- `brand/` — brand brief, logo, màu, font (nguồn sự thật về thương hiệu)
- `clients/` — dự án theo từng khách (mỗi khách một thư mục)
- `repos/` — repo tham khảo (`hyperframes`, `claudedesignskills`, `awesome-claude-video-skills`, `ClaudeAnimationBase`, `claude-animation-skill`, `awesome-ai-motion`, ...)
- `renders/` — đầu ra cuối. Không ghi file render vào nơi khác
- `.agents/skills/` — skill Remotion (`remotion-best-practices`), skill AI video directing (`hypit`), skill hậu kỳ FFmpeg (`video-processing-editing`), skill tạo footage AI qua KIE/kie.ai (`kie-ai-video-production`, kèm `kie-models`), và các design skills

## Luôn làm
1. Đọc `brand/brand-brief.md` trước khi làm bất kỳ video nào. Nếu thiếu file: dừng lại và hỏi người dùng, không tự bịa màu/font/giọng điệu.
2. Xem `repos/` để học cách dựng cảnh trước khi viết code. Tìm ví dụ gần nhất với yêu cầu rồi tái sử dụng pattern.
3. Dùng skill HyperFrames (hoặc skill Remotion nếu dự án dùng Remotion). Chuyển động luôn có easing, không dùng linear (ngoại lệ: tiến trình/loop xoay liên tục, progress bar).
4. Thông số mặc định: **1920×1080, 30 fps**; tiêu đề ≥ 64 px, chữ phụ ≥ 36 px, tương phản ≥ 4.5:1. Chỉ đổi khi brief yêu cầu (vd. 1080×1920 cho Reels/TikTok, 60 fps cho UI demo). Khi đổi, ghi rõ lý do.
5. Render xong: chạy `npm run check`, chụp khung hình, tự sửa lỗi. Lặp lại đến khi sạch (xem mục Kiểm tra).
6. Mọi animation là hàm của frame/thời gian (deterministic): cùng input phải ra cùng output từng pixel.
7. Dùng token từ brand (màu, font, khoảng cách) thay vì hard-code giá trị rải rác. Gom vào một file theme/constants.
8. Tách dữ liệu (văn bản, timing, đường dẫn asset) khỏi component để dễ sửa và tái sử dụng.
9. Giữ vùng an toàn: lề ≥ 5% mỗi cạnh (title-safe), phụ đề tránh vùng UI của nền tảng.
10. Nhịp độ: mỗi cảnh có một thông điệp chính; một ý – một cảnh. Hiện chữ đủ lâu để đọc (≈ 3 từ/giây tối thiểu thêm 0,5 s đệm).
11. Âm thanh (nếu có): chuẩn hoá âm lượng (~ -14 LUFS cho web), nhạc nền thấp hơn giọng ≥ 12 dB, fade in/out; kiểm tra bản quyền asset.
12. Báo cáo ngắn gọn khi xong: đường dẫn file, thông số, các lỗi đã sửa, điểm còn tồn đọng.
13. Footage AI tạo qua KIE (`kie-ai-video-production`): lưu vào `clients/<khach>/<ten-du-an>/assets/kie/` (kèm prompt, task ID, model, credit đã dùng), không ghi thẳng vào `renders/`. Chỉ đưa vào dựng/render sau khi người dùng chốt clip; chạy `scripts/verify_delivery.py` của skill để đối chiếu clip với brief đã duyệt (model, task ID, độ dài, kích thước) trước khi dùng; fps chỉ được báo cáo, cần tự so với brief.

## Không bao giờ
- Dùng `Math.random()` hay `Date.now()` (render phải giống hệt mỗi lần). Cần ngẫu nhiên: dùng PRNG có seed cố định (vd. `random('seed')` của Remotion hoặc hàm seeded tự viết). Cũng tránh `new Date()`, `performance.now()`, `setTimeout`/`setInterval`, CSS animation/transition không điều khiển bằng frame.
- Đặt chữ đè lên logo, dùng quá 2 font (1 display + 1 body).
- Fetch mạng khi render (asset phải ở local, có sẵn trước khi render); không phụ thuộc font hệ thống chưa bundle.
- Hard-code đường dẫn tuyệt đối của máy cá nhân trong code dự án.
- Kéo giãn/méo logo, đổi màu logo ngoài biến thể brand cho phép.
- Dùng nhiều hơn một chuyển cảnh kiểu cầu kỳ trong cùng video; hiệu ứng phải phục vụ nội dung.
- Chữ nhỏ hơn ngưỡng, tương phản thấp, hoặc chữ chạy nhấp nháy > 3 lần/giây (an toàn photosensitive).
- Ghi đè file render cũ của khách; đặt tên có version (`_v01`, `_v02`).
- Commit/xoá thư mục `repos/` hay sửa repo tham khảo; chỉ đọc. Muốn dùng thì copy pattern vào dự án.
- Khẳng định "đã xong" khi chưa chạy check và xem khung hình thực tế.

## Kiểm tra trước khi giao (Definition of Done)
- [ ] `npm run check` pass (lint/type/render test)
- [ ] Chụp tối thiểu: frame đầu, giữa mỗi cảnh, frame cuối; xem bằng mắt (cắt chữ, tràn, đè logo, sai màu)
- [ ] Render 2 lần cho cùng frame → kết quả giống nhau
- [ ] Tương phản ≥ 4.5:1, cỡ chữ đạt ngưỡng, ≤ 2 font
- [ ] Easing mọi chuyển động; không giật đầu/cuối cảnh; loop mượt nếu là loop
- [ ] Độ dài, tỉ lệ khung, fps đúng brief; file mở được (ffprobe)
- [ ] Đặt đúng chỗ: `renders/<khach>/<ten-du-an>_vNN.mp4`

## Quy ước đặt tên & code
- Thư mục dự án: `clients/<khach>/<ten-du-an>/`
- Component: PascalCase, một cảnh một component (`SceneIntro`, `SceneCTA`)
- Thời lượng/timing tính bằng giây rồi quy đổi ra frame (`sec * fps`), không gõ số frame cứng
- Bình luận ngắn giải thích *vì sao* cho timing/easing đặc biệt

## Khi bí
- Ưu tiên đơn giản: bố cục sạch + chuyển động tinh tế thắng hiệu ứng rối.
- Thiếu thông tin quan trọng (thông điệp, CTA, độ dài, nền tảng): hỏi một lần, gom nhiều câu hỏi vào một tin nhắn.
