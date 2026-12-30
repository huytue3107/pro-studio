# Pro Studio

Khung sản xuất **Video, Animation & Motion Graphics** có hỗ trợ AI (rules, quy trình 7 bước, công thức video dùng lại và bộ agent skills cho Remotion, HyperFrames, Hypit, FFmpeg và KIE).

## Cấu trúc repository

| Đường dẫn | Vai trò |
|---|---|
| [CLAUDE.md](CLAUDE.md) | Luật cứng khi sản xuất video (tính deterministic, easing, typography, âm thanh, Definition of Done) |
| [AGENTS.md](AGENTS.md) | Quy trình làm việc 7 bước từ tiếp nhận brief đến QA, render và bàn giao |
| [HYPIT.md](HYPIT.md) | Cẩm nang sử dụng Hypit (SVML/SVS/SVRun, word-anchored editing, generative video direction) |
| [formats/](formats/README.md) | Thư viện công thức video dùng lại (`FORMAT.md` + `SCRIPT_TEMPLATE.md`) |
| `.agents/skills/` | Bộ skills cho agent (Remotion, motion graphics, Hypit, KIE, FFmpeg, ghost-editor) |
| `.claude/` | Cấu hình `settings.json` và skills cho Claude Code |
| `scripts/clone-repos.sh` | Script khởi tạo thư mục làm việc local và clone 12 repo tham khảo vào `repos/` |
| `skills-lock.json` | File khóa nguồn và hash của các skill đã cài |
| `.env.example` | Mẫu biến môi trường (chỉ chứa tên biến, không chứa API key thật) |

### Thư mục làm việc local (không đưa lên Git)

Các thư mục dưới đây bị loại trừ trong `.gitignore` để giữ repo nhẹ và không lộ dữ liệu riêng tư/khách hàng:

- `brand/` — brand brief, logo, font, màu sắc thương hiệu
- `clients/` — dự án, source media, storyboard và asset theo từng khách hàng
- `renders/` — video thành phẩm và thumbnail đầu ra
- `repos/` — 12 repo mã nguồn mở tham khảo (được tải về bằng `scripts/clone-repos.sh`)
- `work/`, `references/`, `output/`, `research/` — dữ liệu tạm và tài liệu tham khảo nội bộ
- `.claude/skills/ghost-editor/library/` — thư viện nhạc/SFX local nặng của `ghost-editor`

## Cài đặt nhanh

1. **Clone repository:**

   ```bash
   git clone https://github.com/huytue3107/pro-studio.git
   cd pro-studio
   ```

2. **Tạo file môi trường local:**

   ```bash
   cp .env.example .env
   ```

   Điền các API key cần dùng vào `.env`: `ELEVENLABS_API_KEY`, `GEMINI_API_KEY`, `KIE_API_KEY`. Không bao giờ commit `.env`.

3. **Tạo thư mục local và tải 12 repo tham khảo:**

   ```bash
   chmod +x scripts/clone-repos.sh
   ./scripts/clone-repos.sh
   ```

   Script sẽ tạo sẵn `brand/`, `clients/`, `renders/`, `work/`, `repos/` và shallow-clone 12 repo tham khảo vào `repos/` (bỏ qua nếu thư mục đã tồn tại).

4. **Khôi phục thư viện nhạc/SFX cho `ghost-editor` (tuỳ chọn):**

   Nếu dùng `ghost-editor`, xem hướng dẫn trong `.claude/skills/ghost-editor/docs/` và chạy `scripts/library_restore.py` bên trong skill để tải lại media local.

## Lưu ý

- Repository này chỉ chia sẻ bộ khung quy trình, rules, formats và skills sạch — không kèm API key, tài liệu khách hàng hay file render.
- Khi làm việc với khách mới, đặt brand brief trong `brand/` và dự án trong `clients/<khach>/<du-an>/`, xuất thành phẩm vào `renders/<khach>/`.
