---
name: kie-ai-video-production
description: "Use when the user requests AI video creation or editing through KIE/kie.ai, including Seedance, image-to-video, reference-video character replacement, storyboard previews, identity drift, duration matching, credit accounting, or failed generation jobs. Not for configuring coding-agent chat providers or standalone image-only tasks."
---

# KIE AI Video Production

Biến brief và tư liệu thành video có thể kiểm tra, đúng model và các chi tiết đã duyệt. Giao tiếp tiếng Việt, dùng đường dẫn tuyệt đối cho tư liệu và bản xuất. Tuân theo công cụ, quyền hạn và chính sách của môi trường đang chạy.

## Chọn Tài Liệu

Chỉ đọc phần cần cho yêu cầu hiện tại:

| Khi cần | Tài liệu |
|---|---|
| Intake, video mẫu, chia cảnh, storyboard, approval | [workflow.md](references/workflow.md) |
| Model, schema, upload, submit, polling, timeout | [kie-api.md](references/kie-api.md); **dùng thêm skill `kie-models` nếu có** |
| Giữ mặt, tóc, body, đổi đồ, nhiều người, đạo cụ | [identity-and-editing.md](references/identity-and-editing.md) |
| Viết prompt theo cảnh và các ví dụ thực tế | [prompting.md](references/prompting.md) |
| Báo giá, credit đã dùng, retry, giới hạn chi phí | [credits-and-recovery.md](references/credits-and-recovery.md) |
| Kiểm tra video, audio, thời lượng, upscale, bàn giao | [quality-and-delivery.md](references/quality-and-delivery.md) |

## Những Quy Tắc Quyết Định

1. Đọc yêu cầu mới nhất và giữ các lựa chọn đã duyệt. Lập `brief.md` ghi model, nguồn, độ dài, resolution, tỷ lệ, audio, nội dung giữ/đổi và điều kiện duyệt. Hỏi đúng thông tin còn thiếu có ảnh hưởng đến kết quả; tiếp tục phần độc lập trong lúc chờ.
2. Kiểm tra file thật trước khi dùng: mở ảnh, xem video và đo metadata. Tên file, thumbnail, file tạm hay lời mô tả không chứng minh nội dung. Đường dẫn local không phải URL cho KIE.
3. Xác minh model và schema hiện tại. Tên Seedance/Seedream, bản Fast/standard, trường reference, thời lượng và resolution không được suy đoán. Model reference-to-video có thể tái tạo cảnh; nó không mặc nhiên là chỉnh sửa video giữ từng pixel.
4. Nếu người dùng yêu cầu duyệt frame trước, tạo và trình bày preview tương ứng timestamp video nguồn, lưu phiên bản được duyệt rồi mới submit video. “Nạp credit” không thay thế duyệt frame. Approval đã có đúng phạm vi thì tiếp tục, không hỏi lại.
5. Khuôn mặt lấy từ reference được người dùng chốt; video nguồn chỉ điều khiển diễn xuất/camera khi yêu cầu thay nhân vật. Trang điểm, tóc hay body không cho phép tự đổi cấu trúc mặt. Đổi khuôn mặt không tự cho phép đổi quần áo.
6. Chữ, logo, số liệu, audio và chuyển động cần chính xác tuyệt đối phải có phương án hậu kỳ và kiểm tra riêng. Prompt không bảo đảm giữ nguyên tuyệt đối. Nêu giới hạn thực tế trước phần generation phụ thuộc vào khả năng đó.
7. Giữ API key trong secret store hoặc môi trường server. Không đưa key vào skill, payload lưu, URL, frontend, ảnh preview, log hay câu trả lời.
8. Kiểm tra giá và credit trước submit; dùng phạm vi và ngân sách đã được cho phép. Không đổi model, hạ resolution, phát sinh batch hoặc retry tốn credit ngoài phạm vi để chữa lỗi âm thầm.
9. Lưu payload, model, thời điểm, taskId ngay khi có. POST timeout là kết quả chưa rõ: không tự submit lại. Polling timeout chỉ kết thúc chờ local, không hủy task trên KIE.
10. Chỉ nhận hoàn thành khi task và file đúng yêu cầu. PNG storyboard hay last-frame không thay cho MP4; trạng thái `success` không chứng minh video đạt chất lượng.

## Công Cụ Kiểm Tra

`scripts/verify_delivery.py` đọc brief JSON, task JSON và video local hoặc metadata ffprobe. Nó kiểm tra model/taskId, trạng thái, container, kích thước, thời lượng và trả credit thực nếu có. Chạy `--help`; hướng dẫn trong [quality-and-delivery.md](references/quality-and-delivery.md).

Công cụ chỉ kiểm tra kỹ thuật. Mặt, chuyển động, chữ và đạo cụ cần xem trực tiếp. Không gọi generation trả phí để thử skill.
