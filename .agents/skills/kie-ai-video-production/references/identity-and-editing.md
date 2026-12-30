# Nhân Vật, Trang Phục Và Đạo Cụ

## Khóa Identity

Một nhân vật cần một source of truth rõ ràng: ảnh mặt đã duyệt, các góc hỗ trợ cùng người, tóc/body notes và phiên bản. Reference video của diễn viên gốc không được làm source of truth khuôn mặt khi đang thay người.

Thứ tự quyết định: sửa đổi mới nhất được user chốt, reference identity chính được chốt, ảnh cùng người hỗ trợ các góc. Nếu reference trông khác đáng kể, làm rõ ưu tiên trước khi đổi mặt. Không trộn mặt từ nhiều ảnh để ra “người đẹp trung bình”.

`identity.md` nên ghi các đặc điểm nhìn thấy: shape mặt/hàm/cằm, tỉ lệ trán, khoảng cách và hình mắt, chân mày, mũi, môi, tai, tông da, đường chân tóc. Không tự gán tên, tuổi, nguồn gốc hay nhận diện người ngoài thông tin user đã cho.

Khi user phàn nàn giống diễn viên gốc: so cận mặt preview với identity master ở góc/biểu cảm tương đương. Kiểm tra eye spacing, nose width, jaw, chin, lip shape. Makeup đẹp hơn không giải quyết identity sai. Không báo điểm similarity nếu chưa dùng phép đo đáng tin và không coi điểm đo là approval.

## Chuẩn Bị Reference

- Ảnh chính: rõ mặt, đủ độ phân giải, ít motion blur/filter, không che mắt/mũi.
- Ảnh hỗ trợ: frontal, 3/4 và profile trái/phải có ích khi source có các góc đó.
- Tránh nhiều reference gần giống nhưng mâu thuẫn tóc, tuổi biểu kiến, makeup hoặc proportions.
- Crop chân dung riêng cho identity khi môi trường cho phép; giữ original. Crop không làm biến dạng aspect của mặt.
- Character sheet bổ trợ góc nhưng những góc sinh mới không phải bằng chứng thật về giải phẫu. Cơ thể/fullbody suy từ portrait cần ghi là đề xuất và duyệt.
- Reference truyền cho model gồm hình ảnh; caption/prompt đơn thuần không thay được ảnh identity.

## Makeup, Tóc Và Body

Makeup: giữ landmark, che quầng/bọng mắt có mức độ, sáng da/má/son/eyeliner theo brief. Tách “búp bê” thành makeup/styling, không tự phóng đại mắt, thu mũi, bóp cằm hoặc xóa toàn bộ skin texture. Giữ người trưởng thành khi input là người trưởng thành.

Tóc: thay texture, density, hướng mái và silhouette phù hợp dáng đầu; giữ trán/tai/skull proportions. Tóc dày không thành helmet, mái không lấp mắt ngoài yêu cầu. Với tóc xoăn tự nhiên, ghi rõ soft irregular curls và strand variation; ánh sáng/nhịp chuyển động nhất quán giữa cảnh.

Body: xác định mức tăng vai/ngực/tay, cơ bụng nổi hay nhẹ. Giữ head-to-body ratio, khớp và gesture; tăng cơ không tự tăng chiều cao. Review cận mặt và fullbody cùng nhau. Không dùng motion blur để che sai anatomy; blur chỉ áp dụng có chủ đích theo motion/brief.

Sửa ảnh appearance bằng công cụ image editing môi trường hỗ trợ, ưu tiên edit cục bộ/mask khi có. Nếu user chỉ định KIE image model, xác minh model image thực; không dùng video model để tạo still. Không tái sinh toàn ảnh mỗi lần sửa một chi tiết nếu có cách giữ cấu trúc tốt hơn.

## Mapping Nhiều Nhân Vật

Gán `Actor_A`, `Actor_B` theo xuất hiện/đồ gốc, không chỉ trái/phải vì họ đổi vị trí. Ghi bảng:

| Source role | Identity | Outfit | Điểm phải giữ |
|---|---|---|---|
| Actor_A, vào đầu clip | Reference A đã duyệt | Outfit A | face, hair, height ratio |
| Actor_B, đứng phía sau | Reference B đã duyệt | Outfit B | face, gesture, interaction |

Đối chiếu khi cùng xuất hiện, xoay người, che khuất, camera đảo trục. Kiểm tra identity swapping, mặt hòa lẫn, mất người, nhân vật phụ bị thay nhầm. Nếu control không đủ, tách shot hoặc compositing theo mask/track thay vì nhồi nhiều identity vào prompt.

## Chỉ Thay Mặt Và Giữ Footage

Giữ tóc/đồ/body/nền theo phạm vi user, chỉ face region và vùng blend cần thiết. Chọn video-edit/motion transfer đã hỗ trợ hoặc face compositing có tracking khi có công cụ phù hợp. Full generative rerender có thể đổi outfit và background dù prompt yêu cầu giữ.

Kiểm tra boundary cổ/tai/hairline, expression, lighting, motion blur và head angle; tay che mặt và quay nghiêng cần xử lý riêng. Giữ audio bằng source track nếu được yêu cầu, recheck sync sau edit.

## Đổi Outfit Theo Timeline

State rõ: `Outfit_1` từ đầu đến mốc, `Transition` trong khoảng xác định, `Outfit_2` sau đó. Bám diễn biến video nguồn nếu user nói “như video mẫu”. Không biến đổi outfit trước khi hành động bắt đầu.

Với cảnh thay đồ, underwear hoặc lớp áo bên dưới chỉ theo yêu cầu và quy tắc môi trường. Không tự sinh khỏa thân, erotic framing hoặc sửa tỷ lệ cơ thể theo cách không được yêu cầu. Nếu provider từ chối, báo đúng lỗi và hỗ trợ điều chỉnh hợp lệ; không né safeguard.

Họa tiết và ren phải theo reference: màu áo, độ rộng dây, nơ, neckline, chiều dài quần, hoa văn, chất liệu và fit. Kiểm tra front/side/back lúc xoay. Không đổi identity vì reference outfit có người khác.

## Handbag Và Branding

Tách object reference khỏi ảnh có bàn tay/người giữ túi nếu có cách edit được phép. Ghi shape, màu, handle, logo, kích thước, vị trí cầm, hướng xoay. Không sao chép bàn tay lớn của ảnh close-up thành bàn tay khổng lồ trong cảnh toàn thân.

Logo/chữ trên túi cần exact: ưu tiên giữ/ghép texture từ ảnh thật với track và perspective; AI có thể tạo giả chữ. Check lúc túi nghiêng, occluded, swing và xuất hiện sau cut. Logo nhìn đúng trong một preview không chứng minh toàn clip đúng.

## Tỉ Lệ Với Bối Cảnh

So người với source actor, camera perspective, contact với sàn, chiều cao ghế/cửa/bàn. Tay ngoài khung là foreground gần camera, không phải chuẩn scale body. Khi giữ layout source, giữ normalized bounding box và head size theo frame; kiểm tra feet grounding và shadow.

Nhân vật bị tí hon: sửa scale/camera placement và quan hệ với đồ nội thất, không chỉ crop phóng ảnh. Nếu source có forced-perspective/hiệu ứng tay khổng lồ, xác định đó là hiệu ứng cần giữ hay lỗi trước khi chỉnh.

## Thử Identity Hiệu Quả

Test theo các điểm khó: frontal close-up, 3/4/profile, biểu cảm mạnh, head turn/occlusion, fullbody có đạo cụ. Chỉ tăng độ phức tạp khi điểm này đạt. Khi drift, thay một yếu tố mỗi lần: reference priority, prompt, denoise/strength nếu schema có, rồi QA lại. Seed cố định hỗ trợ lặp lại nếu có nhưng không khóa identity xuyên các prompt/cảnh.
