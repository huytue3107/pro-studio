# Cẩm nang sử dụng Hypit dành cho AI (AI Video Director & Production Guide)

Tài liệu hướng dẫn các AI Agent (Antigravity, Claude Code, Cursor, Codex, v.v.) vận hành **Hypit** trong workspace **Pro Studio**.

---

## 1. Hypit là gì và vai trò trong Pro Studio?

**Hypit** là hệ thống và ngôn ngữ chuyên biệt giúp AI đóng vai trò như một **Đạo diễn & Nhà sản xuất Video (Director & Producer)**:
- **Workflow Cloning**: Phân tích video viral tham khảo (reference video) thành một workflow hoàn chỉnh có thể tái sử dụng và chỉnh sửa (cảnh quay, phụ đề, B-roll, hiệu ứng).
- **Word-Anchored Editing**: Neo các sự kiện hiển thị, cắt cảnh, B-roll, motion graphics trực tiếp vào **từng từ ngữ trong lời nói** (thay vì cố định mốc thời gian giây cứng nhắc). Khi lời nói hoặc nhịp đọc thay đổi, hình ảnh tự động đồng bộ theo.
- **Generative AI Direction**: Chỉ đạo các mô hình tạo hình ảnh, video, lồng tiếng (Voice/TTS) theo tiêu chuẩn điện ảnh và thẩm mỹ thị giác nhất quán.
- **Quy mô lớn (Batch & Variants)**: Cho phép tạo hàng chục hoặc hàng trăm biến thể video từ cùng một logic kịch bản.

### Ma trận lựa chọn công cụ trong Pro Studio

| Nhu cầu video | Công cụ ưu tiên | Kỹ năng liên quan |
|---|---|---|
| **Video AI đa phương tiện / Clone video viral / Neo B-roll theo lời nói** | **Hypit** | `.agents/skills/hypit/SKILL.md`, `HYPIT.md` |
| **Motion graphics lập trình / Kinetic Typography / UI Demo chính xác** | **Remotion** | `.agents/skills/remotion-best-practices/SKILL.md` |
| **Canvas & visual animation nhanh** | **HyperFrames** | `repos/hyperframes` |
| **Cắt ghép video thô / Tách stem Demucs / Lồng tiếng hàng loạt dài phút** | **FFmpeg + Python** | `.agents/skills/video-processing-editing/SKILL.md` |

---

## 2. Cấu trúc 3 thành phần của Hypit

1. **Hypit Skill** (`.agents/skills/hypit/` & `.claude/skills/hypit/`):
   - Chứa toàn bộ tri thức đạo diễn, cẩm nang viết prompt (Craft playbooks), cú pháp kịch bản (SVML/SVS/SVRun) và tài liệu tham khảo chi tiết tại thư mục `references/`.
2. **Hypit CLI Executable** (`@hypit/hypit`):
   - Đã cài đặt toàn cục: `/opt/homebrew/bin/hypit`.
   - Cung cấp toàn bộ lệnh kiểm tra kịch bản (`check`), lập kế hoạch (`plan`), build video (`build`), bóc tách media (`media`), căn chỉnh lời nói (`transcribe`), tải video (`download`), và bật preview Studio (`studio`).
3. **Dự án Hypit của khách hàng** (`clients/<khach>/<du-an>/`):
   - Thư mục dự án độc lập, chứa `package.json` với `"hypit": { "project": true }`, các tệp kịch bản SVML/SVS và file build SVRun.

---

## 3. Quy trình 6 bước thực hiện một dự án Hypit

### Bước 1: Tiếp nhận brief & Tải video mẫu (nếu có)
- Khách hàng cung cấp link video mẫu (YouTube, TikTok, Reels, v.v.):
  ```bash
  hypit download "<URL>" --destination clients/<khach>/<du-an>/references/source.mp4
  ```
- Lập file `BRIEF.md` (mục tiêu của khách) và `TREATMENT.md` (giải pháp nghệ thuật, hình ảnh, phong cách của AI).

### Bước 2: Phân tích Reference & Bóc tách lời nói
- Trích xuất khung hình dạng lưới (tile grid) để quan sát cấu trúc hình ảnh:
  ```bash
  hypit media tiles clients/<khach>/<du-an>/references/source.mp4 --interval 1s --out clients/<khach>/<du-an>/references/tiles.png
  ```
- Căn chỉnh lời nói từng từ (Speech-to-text word-level alignment bằng WhisperX):
  ```bash
  hypit transcribe clients/<khach>/<du-an>/references/source.mp4 --out clients/<khach>/<du-an>/references/transcript.json
  ```
- Ghi nhận phân tích vào `ANALYSIS.md` (lý do video thu hút) và `TIMELINE.md` (sự kiện từng giây/từng từ).

### Bước 3: Soạn thảo kịch bản & Neo sự kiện theo từ ngữ (Word-Anchoring)
- Tạo kịch bản trong `authors/main.svml` (hoặc `.svs`):
  - Định nghĩa `<script>` với lời thoại, vai nói (Role), và các điểm nhấn (Cues/Moments).
  - Neo visual clip, B-roll, hoặc Motion Graphic vào từ khóa cụ thể:
    * Ví dụ: Khi người nói phát âm từ "Vietnam", kích hoạt thẻ hình ảnh hoặc bản đồ xuất hiện; khi nói "discount", hiện nhãn giá.
  - Khi người nói đọc nhanh hay chậm, các layer đồ họa tự động dịch chuyển khớp với từ đó mà không làm vỡ timeline.

### Bước 4: Chỉ đạo Prompt & Model (Directing the Material)
- Đọc kỹ tài liệu trong `.agents/skills/hypit/references/playbooks/craft/`:
  - `image-direction.md`: Quy tắc tạo hình ảnh nhất quán (casting, composition, framing, camera angle).
  - `video-direction.md`: Chỉ đạo chuyển động máy quay và hành động diễn xuất của mô hình video.
  - `voice-direction.md`: Chỉ đạo nhịp điệu, ngữ điệu, cảm xúc cho voice synthesis.
  - `b-roll.md` & `motion-graphics.md`: Nguyên tắc chọn góc hình phụ và phân cấp thị giác.

### Bước 5: Kiểm tra, báo giá & Thực thi Build
- **Kiểm tra cú pháp**:
  ```bash
  hypit check authors/main.svml
  ```
- **Lập kế hoạch thực thi (Dry-run)**:
  ```bash
  hypit plan build.svrun
  ```
- **Kiểm tra chi phí trước khi chạy (BẮT BUỘC)**:
  ```bash
  hypit pricing build.svrun
  ```
  > **LƯU Ý QUAN TRỌNG VỀ TÀI CHÍNH**: Báo cáo chi phí dự kiến cho người dùng trước khi tiến hành sinh asset AI tốn phí.
- **Tiến hành Build**:
  ```bash
  hypit build build.svrun --follow
  ```

### Bước 6: Tự kiểm tra, Studio Preview & Xuất bản
- Xem lại và tinh chỉnh timeline trên giao diện trực quan:
  ```bash
  hypit studio --run build.svrun
  ```
- Chụp frame kiểm tra chất lượng (Audit):
  ```bash
  hypit snapshot --studio <studio-url>
  ```
- Xuất file video hoàn thiện và lưu đúng quy định vào:
  ```
  renders/<khach>/<du-an>_v01.mp4
  renders/<khach>/<du-an>_v01_thumb.png
  ```
- Dùng `ffprobe` kiểm tra lại codec H.264, âm thanh chuẩn hóa -14 LUFS theo đúng luật cứng trong `CLAUDE.md`.

---

## 4. Cấu trúc thư mục chuẩn của một dự án Hypit

Khi tạo dự án mới cho khách hàng theo engine Hypit, tạo cấu trúc như sau:

```text
clients/<khach>/<du-an>/
├── package.json               # Có thuộc tính: { "hypit": { "project": true } }
├── BRIEF.md                   # Yêu cầu và mục tiêu của khách hàng
├── TREATMENT.md               # Phong cách, thẩm mỹ, tone & manner do AI đề xuất
├── CHANGELOG.md               # Nhật ký các phiên bản
├── references/                # Dữ liệu phân tích video mẫu
│   ├── source.mp4
│   ├── tiles.png              # Lưới khung hình trích xuất từ source
│   ├── transcript.json        # Timestamp chi tiết từng từ
│   ├── ANALYSIS.md            # Phân tích nhịp điệu, visual hook, tâm lý
│   └── TIMELINE.md            # Bảng giải mã từng cảnh
├── authors/                   # Kịch bản sản xuất
│   ├── main.svml              # Kịch bản chính (SVML / SVS)
│   └── components/            # Các component đồ hoạ tùy chỉnh (nếu có)
├── assets/                    # Asset cục bộ (logo, ảnh có sẵn, font)
└── build.svrun                # Tệp cấu hình thực thi build
```

Nội dung tệp `package.json` tối thiểu:
```json
{
  "name": "ten-du-an",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "hypit": {
    "project": true
  }
}
```

---

## 5. Bảng tra cứu lệnh CLI nhanh (Cheat Sheet)

| Lệnh | Mục đích |
|---|---|
| `hypit version` | Kiểm tra phiên bản CLI đang kích hoạt |
| `hypit doctor` | Chẩn đoán môi trường, tài khoản và công cụ hệ thống |
| `hypit auth status` | Kiểm tra trạng thái đăng nhập/API credentials |
| `hypit download <url> --destination <path>` | Tải video tham khảo qua yt-dlp |
| `hypit transcribe <media> --out <path>` | Chạy WhisperX bóc tách timestamp từng từ |
| `hypit media tiles <video> --interval 1s` | Tạo ảnh lưới các khung hình để phân tích thị giác |
| `hypit media probe <video>` | Kiểm tra chi tiết kích thước, fps, duration, audio streams |
| `hypit check <source.svml>` | Kiểm tra lỗi cú pháp tệp kịch bản |
| `hypit plan <build.svrun>` | Xem trước pipeline các asset sẽ sinh ra mà không tốn tiền |
| `hypit pricing <build.svrun>` | Xem bảng ước tính chi phí API |
| `hypit build <build.svrun> --follow` | Thực hiện build video và theo dõi tiến trình |
| `hypit studio --run <build.svrun>` | Khởi chạy trình duyệt Studio để duyệt và chỉnh sửa trực quan |
| `hypit get <build-id> --output <name> --to <path>` | Xuất file video kết quả ra đường dẫn chỉ định |

---

## 6. Luật cứng cần tuân thủ khi dùng Hypit (CLAUDE.md Compliance)

1. **Định dạng & Nơi lưu**: Render cuối cùng **bắt buộc** phải lưu vào `renders/<khach>/<du-an>_vNN.mp4`.
2. **Không ghi đè**: Mỗi lần render xuất bản phiên bản mới phải tăng version (`_v01`, `_v02`, `_v03`).
3. **An toàn chữ & bố cục**:
   - Safe area ≥ 5% mỗi cạnh.
   - Tiêu đề ≥ 64px, chữ phụ ≥ 36px, tương phản màu ≥ 4.5:1.
   - Tránh vùng UI của TikTok/Reels (nút like, caption dưới đáy).
4. **Âm thanh**: Chuẩn hóa độ lớn âm thanh đạt ~ -14 LUFS, nhạc nền luôn thấp hơn giọng nói ≥ 12 dB.
5. **Xác thực trước khi bàn giao**: Luôn kiểm tra bằng `ffprobe` và xem khung hình thực tế trước khi thông báo hoàn tất.
