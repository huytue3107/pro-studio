# Quy Trình Sản Xuất

## 1. Chốt Phạm Vi Từ Lịch Sử

Đọc yêu cầu gần nhất cùng các lựa chọn đã duyệt. Một câu “oke” chỉ duyệt phương án đang được trình bày, không duyệt mọi phương án cũ. Nếu không còn thấy phương án A/B, tìm lại artifact hoặc đoạn trao đổi tương ứng; không tự gán nghĩa.

Phân biệt các yêu cầu:

| Yêu cầu | Hướng xử lý |
|---|---|
| Tạo cảnh mới từ mô tả | Text-to-video |
| Animate ảnh đã chốt | Image-to-video, ưu tiên first frame nếu phù hợp |
| Tái hiện motion/camera của video mẫu | Reference video hoặc motion-control có schema hỗ trợ |
| Giữ footage, đổi face/outfit/object | Video-edit thật hoặc compositing/tracking; kiểm tra khả năng model |
| Giữ infographic và chữ y nguyên | Animate layer từ ảnh gốc; AI chỉ tạo phần phù hợp |
| Đổi lời thoại hoặc ngôn ngữ | Lip-sync/dubbing chuyên dụng, xác minh audio/identity |

Không gọi một video “đã sửa” nếu chỉ tạo lại cảnh tương tự. Khi user chỉ định model, giữ lựa chọn đó; nếu không hỗ trợ thì nêu hạn chế cụ thể và chuẩn bị phương án thay thế để họ chọn.

## 2. Brief Có Thể Kiểm Tra

Ghi các trường sau vào `brief.md` và bản contract JSON cho kiểm tra kỹ thuật:

- Mục tiêu, tư liệu nguồn, danh tính nhân vật và vai trò của từng reference.
- Model người dùng yêu cầu; model ID được xác minh; mode và schema date.
- Thời lượng nguồn đo được và thời lượng đích; resolution, kích thước, aspect ratio, FPS.
- Giữ/đổi face, tóc, makeup, body, quần áo, vật thể, nền, camera, hành động, chữ và audio.
- Timeline thay đổi: outfit trước/sau, thời điểm chuyển, object xuất hiện.
- Phiên bản preview, approval hiện có, phạm vi chưa được duyệt.
- Budget/attempts đã cho phép, giá ước tính, quy tắc retry.
- Điều kiện nghiệm thu và thư mục output.

Chỉ hỏi câu có ảnh hưởng đáng kể. Ba vấn đề thường cần hỏi: ai thay vai nào; mốc đổi outfit; có giữ audio gốc không. Dùng mô tả “người bên trái ở đầu clip” kèm thumbnail khi vị trí có thể đảo trong cảnh.

## 3. Kiểm Tra Tư Liệu

1. Xác nhận path tồn tại, file có dữ liệu và định dạng thật. Unicode, dấu cách, `#` cần truyền thành argument được quote an toàn.
2. Đo video bằng ffprobe: video/audio stream, duration, dimensions, frame rate, rotation, codec. Không suy ra thời lượng từ tên file.
3. Xem đầu, giữa, cuối và mọi cut/transition. Trích frame tại hành động chính, không chỉ lấy cách đều.
4. Đặt scene log: timestamp, camera, actor, outfit, đạo cụ, lời thoại và occlusion.
5. Giữ bản gốc; normalization/conversion vào bản mới. HEIC cần bản PNG/JPEG đúng orientation; MOV cần kiểm tra codec/HDR chứ không chỉ đổi đuôi.
6. Với file tạm `.tmp.driveupload/...`, kiểm tra type và nội dung. Nếu thiếu tư liệu cần thiết, hỏi path chính xác hoặc gửi lại file; không giả vờ đã xem.

```bash
ffprobe -v error -show_format -show_streams -of json '/absolute/source.mp4'
ffmpeg -n -ss 4.2 -i '/absolute/source.mp4' -frames:v 1 '/absolute/frames/source-04.20.png'
```

## 4. Storyboard Và Preview

Preview phải là đề xuất cùng nội dung với video nguồn khi user yêu cầu sửa video mẫu. Không thay bằng character sheet chung hoặc ảnh đẹp ở bối cảnh khác.

Cho mỗi shot, ghi `shot_id`, `source_in/out`, frame source, frame preview, actor mapping, outfit/object state, motion, camera, audio và acceptance checks. Bắt đầu bằng một frame cận mặt và một frame có tỉ lệ toàn thân để bắt lỗi sớm; sau đó mở rộng các góc khó và điểm chuyển.

Trình bày cạnh nhau hoặc grid có nhãn: timestamp, trạng thái “source / proposed / approved”, phiên bản. Chú thích đặt ngoài nội dung frame và không đưa lên video final nếu không được yêu cầu.

Nếu user yêu cầu duyệt trước video: dừng ở preview sau khi hoàn thành phần có thể duyệt. Lưu chính xác những frame đã được chấp thuận. Thay đổi identity/outfit quan trọng sau approval cần preview mới cho phần đó; giữ approval các phần khác.

Still preview chỉ kiểm tra appearance/composition. Nó không chứng minh temporal consistency, đúng motion hay lipsync. Test clip, nếu được cho phép và có giá rõ, mới kiểm tra được phần này.

## 5. Chia Clip Dài

Kiểm tra giới hạn cả input-video lẫn output duration, tổng reference length, số file và size. Nếu nguồn dài hơn khả năng model, không đặt `duration` ngoài enum/range.

Chia theo cut tự nhiên và các mốc outfit; giữ source timestamps để ráp đúng. Nếu có overlap, trừ overlap khi tính tổng và loại frame trùng lúc ráp. Dùng các reference đã chốt, ánh sáng và continuity notes xuyên suốt. Last-frame làm đầu clip sau chỉ khi mode/schema tương thích và frame đó đủ chất lượng.

Tính số segment, chi phí và nguy cơ mất continuity trước generation. Segment video gốc thành nhiều reference có thể làm tổng reference seconds bị tính phí nhiều lần; không coi chia clip là miễn phí.

Khớp duration không bằng khớp hành động. Không kéo chậm video để che việc model bỏ động tác hoặc lấy đoạn đóng băng dài để lấp thiếu cảnh. Chỉ trim đuôi dư hoặc retime nhỏ khi phù hợp và nằm trong brief.

## 6. Hồ Sơ Project Và Tiếp Tục Sau Gián Đoạn

Tạo bộ hồ sơ vừa đủ dưới output directory do user chỉ định:

```text
brief.md
identity.md
storyboard.md
approvals.md
requests/shot-01-v1.json
tasks/shot-01-v1.json
credits.csv
qa.md
frames/
clips/
final/
```

Không tạo mọi file cho một tác vụ nhỏ. Với công việc dài, cập nhật `storyboard.md` và `CHANGELOG.md` sau approval, submit, completion hoặc lỗi quan trọng. Log phải bỏ secrets và chỉ giữ thông tin cần cho tiếp tục.

Khi resume, đọc brief/approval/taskId trước. Poll task đang có, kiểm tra file đã tải, rồi tiếp tục phần chưa xong. Không tạo lại task do mất context. Bàn giao ghi rõ kết quả, phần chưa đạt, task pending và chi phí được xác nhận.
