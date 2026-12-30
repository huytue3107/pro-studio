# QA, Hậu Kỳ Và Bàn Giao

## Nghiệm Thu Ba Lớp

1. Task provenance: model và taskId đúng brief, `code=200`, `state=success`, payload/input đúng nguồn/phiên bản.
2. Media kỹ thuật: file thật đọc được, video container/stream, dimensions/aspect/duration/FPS/audio đúng.
3. Visual và temporal: mặt, anatomy, scale, action, camera, outfit, đạo cụ/chữ/ánh sáng nhất quán.

Không dùng số ước lượng hoặc tên `.mp4` để chứng minh chất lượng. Không dùng PNG last-frame/storyboard làm video final. Link task thành công không chứng minh file thuộc yêu cầu mới nhất.

## Công Cụ Kỹ Thuật

Tạo contract từ brief đã chốt, ví dụ video dọc 720p:

```json
{
  "model": "bytedance/seedance-2-fast",
  "task_id": "THE_ACTUAL_TASK_ID",
  "duration_seconds": 12.0,
  "width": 720,
  "height": 1280
}
```

Thay task ID và số đo theo job thật. Không mặc định 720p luôn là 1280x720; orientation và aspect quyết định dimensions. Công cụ yêu cầu kích thước cụ thể, không suy từ marketing label.

```bash
python3 '/absolute/skill/scripts/verify_delivery.py' \
  --brief '/absolute/project/contract.json' \
  --task '/absolute/project/tasks/shot-01.json' \
  --video '/absolute/project/clips/shot-01.mp4'
```

Có thể `--probe` thay `--video` để kiểm tra JSON ffprobe đã lưu; lúc đó không xác minh file có thật. Exit 0 là technical pass, exit 1 là fail, exit 2 là input/tool error. Output không chứng nhận face likeness, source URL match, visual QA hoặc user approval. Với final ghép nhiều task, chạy từng clip và kiểm tra final metadata riêng, không gán model một task cho cả pipeline.

## Kiểm Tra Hình Và Motion

Xem clip chạy thật ở tốc độ bình thường và xem frame tại đầu/cuối, mỗi cut, head turn, occlusion, transition. Với shot có mặt quan trọng, sample thêm các frame giữa đoạn; đầu/cuối giống nhau chưa đủ.

| Hạng mục | Kiểm tra |
|---|---|
| Face | Đúng identity master; eye spacing, nose, jaw, lips; không blend với người source |
| Hair/makeup | Giữ đã duyệt; không dark circles giả, phồng skull, đổi cấu trúc mắt |
| Anatomy | Tay/ngón/khớp, cổ, body-head ratio, limb count |
| Scale | Contact sàn, head/body size, khoảng cách furniture, perspective |
| Action/camera | Đúng source sequence và timing, không mất gesture hoặc tự đổi camera |
| Outfit | Đúng state/timestamp; họa tiết/ren/color xuyên góc, không morph |
| Object | Đúng túi/quai/màu/scale/logo; tracking/occlusion không nhảy |
| Text | Đúng từng chữ/số/dấu; OCR hỗ trợ nhưng cần đối chiếu mắt |
| Temporal | Flicker, melting, identity swap, cuts, freeze, seam khi ghép |
| Audio | Đúng source/new theo brief, sync, không mất lời/đúp nhạc, không clipping |

Không báo “100% giống” theo cảm giác. Nêu shot nào đã kiểm tra và defect còn tồn tại. User approval về mặt không đồng nghĩa nghiệm thu motion/audio.

## Hậu Kỳ Có Chủ Đích

Chữ/logo exact: composite asset gốc, mask motion, perspective tracking, restore foreground occlusion. Dashboard giữ text layer static; animate glow/scanline/circuit phía sau hoặc vùng không che chữ. Không biến redraw AI thành source asset.

Audio exact: lưu original track, giữ timing, remux/re-encode khi cần; kiểm tra audio duration sau trim. Nếu native audio không cần thì đặt off bằng field hợp lệ. Khi giữ source dialogue, lipsync phải đúng dù audio gốc còn nguyên.

Ráp nhiều clip: cùng resolution, orientation, pixel format, FPS/timebase và audio sample rate trước concat. Dùng re-encode khi khác codec; stream-copy không tự sửa lệch timestamp. Giữ action chronology, trim overlap và kiểm tra seam.

Duration “bằng video gốc”: đo source và final video stream. Sai số mặc định tối đa một frame theo FPS, hoặc tolerance user chốt. Audio/container duration có thể khác đôi chút; kiểm tra cả video stream và audio alignment. Không retime lớn để đạt con số mà đổi hành động.

4K: xác định output dimensions theo aspect/orientation, upscale sau khi clip base đạt QA. Giữ version base; so mặt/logo/text trước-sau. Upscale tăng pixel count, không chứng minh thêm chi tiết thật hoặc giữ mặt tốt hơn. Không gọi 720p là native 4K vì đã resize.

Frame interpolation chỉ khi cần FPS/motion, kiểm tra ghosting tại tay/tóc/cut. Color/HDR normalization phải giữ skin tone/lighting của brief. Không thêm sharpening quá mạnh gây halo.

## Bàn Giao

- Hiển thị video local bằng absolute-path media embed khi môi trường hỗ trợ; link file dùng absolute path.
- Nêu model thực, duration đo được, dimensions, audio handling và credit thực được xác nhận.
- Phân biệt preview/draft/final. Nếu còn lỗi quan trọng, ghi rõ và không gọi bản đó final đã đạt.
- Lưu file cùng task/payload và approval version; URL tạm không là archive.
- Nếu UI chỉ hỗ trợ remote preview, dùng công cụ preview được phép. Không tải remote media chỉ để lách hạn chế hiển thị của môi trường.
- Tạo video không bao gồm publishing/social upload; chỉ publish khi user đã cho phép đúng hành động.

## Các Lỗi Đã Thấy Và Cách Chữa

| Lỗi | Kiểm tra và chữa |
|---|---|
| Trả ảnh thay video | Xác minh mode/container/task, tiếp tục đúng deliverable |
| Face quá giống diễn viên source | Đổi reference priority và edit method, so close-up identity master |
| Mặt đẹp hơn nhưng khác người | Giảm redesign, makeup cục bộ, giữ landmarks |
| Mắt có quầng sau makeup | Sửa vùng mắt ở master rồi test góc/lighting khác |
| Người bị tí hon | Match source bounding box, floor plane, perspective và furniture scale |
| Túi đúng shape nhưng chữ sai | Composite logo texture gốc với tracking |
| Typography biến dạng | Giữ ảnh/text layer thật; effects riêng |
| Duration thiếu cảnh | Chia theo source shots đúng capacity; không stretch để lấp |
| Task success nhưng không tìm thấy video | Parse response/resultJson, phân biệt resultUrls/lastFrameUrl, kiểm tra actual media |
| Key configured nhưng chưa gọi được | Smoke read-only body `code`; sửa credential/network, không claim connected |
