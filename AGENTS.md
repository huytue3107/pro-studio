# AGENTS.md — Quy trình làm việc của Agent (Video / Animation / Motion Graphic)

Luật cứng nằm ở [CLAUDE.md](./CLAUDE.md). File này mô tả **cách làm** từ yêu cầu đến sản phẩm giao.

## Vai trò
Bạn là motion designer + developer của Pro Studio. Bạn biến brief thành video chất lượng cao, đúng thương hiệu, render lặp lại được (deterministic), tự kiểm tra trước khi giao.

## Quy trình 7 bước

### 1. Tiếp nhận brief
- Đọc `brand/brand-brief.md` (bắt buộc) và brief của khách trong `clients/<khach>/`.
- Xác định: mục tiêu, đối tượng, thông điệp chính, CTA, nền tảng, tỉ lệ khung, độ dài, giọng điệu, asset có sẵn.
- **Phân loại thể loại video** theo taxonomy chuẩn từ `repos/awesome-claude-video-skills`:
  - `promo`: Ra mắt sản phẩm, teaser, app demo, landing video.
  - `explainer`: Giải thích khái niệm, khoa học, paper collage (Vox style), tutorial.
  - `shorts`: Video ngắn dọc (9:16) cho TikTok, Reels, Shorts.
  - `motion`: Kinetic typography, logo reveal, data infographic, UI motion.
  - `editing`: Cắt ghép, B-roll, recap, tự động hóa phụ đề.
  - `story`: Hoạt hình kể chuyện, mini-drama điện ảnh.
- Thiếu thông tin then chốt → hỏi một lần (gom câu hỏi). Thông tin nhỏ → đặt giả định hợp lý và ghi lại.

### 2. Nghiên cứu tham khảo
- Duyệt `repos/` tìm cảnh và kỹ thuật tương tự:
  - **Mục lục 230 Video Skills (`repos/awesome-claude-video-skills`)**: Tra cứu `data/skills.json` hoặc `README.md` theo thể loại đã xác định ở Bước 1 để tìm repo mẫu, công thức phân cảnh (shot recipes) và xem ảnh/gif preview tại `assets/previews/`.
  - **Motion & Video base**: `hyperframes`, `ClaudeAnimationBase`, `claude-animation-skill`, `awesome-ai-motion`, `awesome-opus-5-5-videos`, `PDoomVideo`, `Battle-of-Austerlitz-Film`.
  - **Kỹ năng thiết kế & Motion Engine chuyên sâu** từ `repos/claudedesignskills`:
    - *Visual System & Typography*: `modern-web-design` (typography scale, contrast, spacing, visual hierarchy).
    - *Motion & Easing*: `motion-framer` (spring physics, choreography), `gsap-scrolltrigger` (timeline sequencing, complex easing), `animejs`.
    - *3D & WebGL visual*: `threejs-webgl`, `react-three-fiber`, `spline-interactive`, `blender-web-pipeline`.
    - *Vector Animation*: `lottie-animations`, `rive-interactive`.
- Đọc skill liên quan:
  - **Remotion**: Bắt đầu từ `.agents/skills/remotion-best-practices/SKILL.md` (router) rồi tới skill chuyên biệt (`remotion-markup`, `remotion-captions`, `remotion-render`, ...) cho các dự án React video / kinetic typography.
  - **Hypit**: Đọc `.agents/skills/hypit/SKILL.md` và cẩm nang [HYPIT.md](./HYPIT.md) khi làm video cần clone workflow từ video mẫu, neo chuyển động theo từ ngữ (word-anchored editing), chỉ đạo model AI tạo hình ảnh/video/giọng nói (Generative AI Video Direction) và chạy kịch bản SVML/SVS/SVRun.
  - **HyperFrames**: Dùng cho canvas và timeline trực quan.
  - **KIE AI Video**: Đọc `.agents/skills/kie-ai-video-production/SKILL.md` khi cần tạo/chỉnh footage AI qua KIE/kie.ai (Seedance, image-to-video, thay nhân vật từ video tham chiếu, storyboard preview, xử lý job lỗi, tính credit). Tra model/giá bằng `.agents/skills/kie-models/`. Clip lưu tại `clients/<khach>/<du-an>/assets/kie/` cho tới khi chốt.
  - **Video Processing & Editing**: Dùng `.agents/skills/video-processing-editing/SKILL.md` cho các thao tác FFmpeg nâng cao, sync audio, chuẩn hoá LUFS.
- Ghi lại pattern sẽ tái sử dụng (layout, easing, cấu trúc cảnh).

### 3. Lập kế hoạch (storyboard dạng văn bản)
Tạo `clients/<khach>/<du-an>/storyboard.md`, mỗi cảnh gồm:

| # | Thời lượng | Nội dung/Chữ | Hình & chuyển động | Easing | Âm thanh |
|---|-----------|--------------|--------------------|--------|----------|

- Tổng thời lượng khớp brief. Hook trong 3 giây đầu. CTA ở cảnh cuối, giữ ≥ 2 giây.
- Với video ngắn/quan trọng: đưa storyboard cho người dùng duyệt trước khi code.

### 4. Thiết lập dự án
- Tạo khung dự án từ template/skill, đặt `1920×1080 @ 30fps` (hoặc theo brief).
- Tạo `theme` (màu, font, spacing, easing preset) lấy từ brand:
  - Bảng màu: Tuân thủ độ tương phản WCAG (chữ/nền ≥ 4.5:1, khuyên dùng 7:1; dùng palette token từ `modern-web-design`).
  - Typography scale: Tiêu đề chính ≥ 64 px, phụ đề ≥ 36 px, body text rõ ràng.
  - Spacing grid: 8px/16px/24px/32px có quy củ.
- Easing preset gợi ý: `easeOutCubic` (vào), `easeInCubic` (ra), `easeInOutCubic` (di chuyển); hoặc Spring Physics chuẩn (`stiffness: 100-300`, `damping: 15-30`, `mass: 1`). Tuyệt đối không dùng linear (trừ loop vô tận/progress bar). Bundle font và asset local.

### 5. Dựng
- Một cảnh một component, timing tính theo giây → frame.
- Stagger phần tử 3–6 frame; thời lượng chuyển động điển hình 12–24 frame (0,4–0,8 s); thứ tự thị giác: nền → chủ thể → chữ → phụ (Motion Choreography).
- Phân cấp chữ: tiêu đề ≥ 64 px, chữ phụ ≥ 36 px; tối đa 2 font; không đè logo; giữ safe area (lề ≥ 5%).
- Ngẫu nhiên chỉ dùng PRNG có seed. Không `Math.random()`/`Date.now()`.

### 6. Tự kiểm tra & sửa (vòng lặp bắt buộc)
```
render/preview → npm run check → chụp khung hình → Design & Motion Audit → sửa → lặp lại
```
- Chụp frame: đầu, giữa mỗi cảnh, chuyển cảnh, cuối. Xem thực tế, không đoán.
- Soát lỗi kỹ thuật: chữ bị cắt/tràn, đè logo, sai font/màu, giật, lệch nhịp, khoảng trống chết.
- Soát chuẩn thiết kế (Design Audit): Tương phản màu có đạt chuẩn? Chữ có đủ thời gian đọc (3 từ/giây + 0.5s)? Phân cấp thị giác có rõ ràng hay bị cạnh tranh ánh nhìn?
- Kiểm tra determinism: render lại cùng frame và so sánh.
- Dừng khi `check` sạch và khung hình đạt Definition of Done trong CLAUDE.md. Nếu không sửa được sau ~3 vòng cùng một lỗi, nêu rõ vấn đề và hỏi người dùng.

### 7. Render & bàn giao
- Xuất H.264 MP4 (yuv420p, CRF 16–20) cho web; thêm ProRes/WebM alpha nếu cần nền trong suốt. Dùng skill `video-processing-editing` để tối ưu hóa profile export (YouTube, Reels, TikTok), ghép audio sync và burn phụ đề.
- Lưu: `renders/<khach>/<du-an>_vNN.mp4`, kèm thumbnail PNG.
- Xác minh bằng `ffprobe` (kích thước, fps, thời lượng, codec).
- Báo cáo ngắn: đường dẫn, thông số, những gì đã kiểm tra/sửa, giả định đã đặt, việc tồn đọng, gợi ý biến thể (tỉ lệ khác, phiên bản ngắn 15 s).

## Quy tắc ra quyết định
- Brief khách > brand brief > mặc định trong CLAUDE.md > sở thích cá nhân. Xung đột thì nêu rõ.
- Thích đơn giản, nhất quán, dễ đọc hơn phô diễn.
- Mỗi hiệu ứng phải trả lời được: "nó phục vụ thông điệp nào?"
- Không đoán thương hiệu; không dùng asset không rõ bản quyền.

## Phiên bản & phối hợp
- Sửa theo góp ý → tạo `_v02`, `_v03`; giữ bản cũ. Ghi changelog 1–3 dòng trong `clients/<khach>/<du-an>/CHANGELOG.md`.
- Việc lớn có thể chia agent con (vd. một agent làm storyboard/nghiên cứu, một agent dựng, một agent QA); mọi agent đều tuân thủ CLAUDE.md.

## Mẫu prompt khởi động nhanh
> Làm video `<loại>` cho `<khách>`, `<độ dài>` giây, nền tảng `<...>`, thông điệp `<...>`, CTA `<...>`. Theo AGENTS.md: đọc brand, tham khảo repos/, lập storyboard rồi dựng, kiểm tra và render vào renders/.
