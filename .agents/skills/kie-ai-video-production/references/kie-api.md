# KIE API Và Model

Thông tin đối chiếu tài liệu chính thức ngày 2026-10-11. Mọi model ID, enum, limit và giá phải kiểm tra lại khi chạy; ví dụ dưới đây không thay schema hiện tại. Dùng skill `kie-models` nếu đã có.

## Xác Thực Và Kết Nối

Base API: `https://api.kie.ai`; auth: `Authorization: Bearer $KIE_API_KEY`. Dùng credential hiện có đúng scope, không nhúng key người dùng từng gửi vào tài liệu. Local config không chứng minh kết nối: một request read-only thành công với `code=200` mới là bằng chứng.

Key thiếu thì chuẩn bị brief/payload trước, báo đúng phần bị chặn. Không đọc hàng loạt secret notes, không in môi trường, không tạo key mới hay thay config khác khi không cần. Ứng dụng web gửi task qua server, không gọi KIE bằng key từ browser.

## Discovery Trước Submit

1. `GET /api/v1/models`, lấy `data.models[].model`. Có thể filter `taskType`, `provider`, `q`; URL-encode query có khoảng trắng.
2. `GET /api/v1/models/{model}/schema`, đọc `data.openapi`, `servers`, `paths`, method, request body, required, enum và constraint. Giữ slash trong model path. `openapi=null` nghĩa là chưa có schema tại endpoint đó.
3. `GET /api/v1/models/{model}/price` và `/success-rate`; thiếu dữ liệu reliability là unknown.
4. `GET /api/v1/chat/credit` trước generation. `data` là số dư, có thể thập phân. ([Credits](https://docs.kie.ai/common-api/get-account-credits))

Discovery/schema endpoints là hướng dẫn từ skill `kie-models`; nếu endpoint không tồn tại hoặc quyền bị chặn, tra trang model chính thức. Không chuyển `404/null` thành request tự đoán. Web examples thường không hiện đầy đủ field limits.

Phải phân biệt field nhận object, string, array, number với string enum. Resolve `$ref` bằng JSON Pointer: URL decode từng segment, xử lý `~1`/`~0`, giữ whitespace trong component name. `oneOf` có required riêng cho mỗi nhánh; không trộn các nhánh.

## Chọn Model Theo Khả Năng

| Mode | Cần xác minh |
|---|---|
| Text-to-video | duration, camera, aspect, native audio, prompt length |
| Image-to-video | first frame, last frame, image dimensions, allowable motion |
| Reference/multimodal | số ảnh/video/audio, reference limits, mapping syntax, output duration |
| Motion-control | pose/action transfer, camera ownership, actor orientation |
| Video-edit | video input, identity/object replacement, thời lượng/audio được giữ |
| Lip-sync | audio/video input, languages, face continuity, timing |
| Upscale/interpolation | actual pixel dimensions, FPS, duration, billing unit |

Seedance là video; Seedream là image. Nếu user nói tên/version không khớp catalog, xác minh rồi làm rõ, không tự sửa tên và báo đã dùng đúng model.

Tên Fast không chứng minh giá rẻ hơn hoặc chất lượng thấp hơn cho mọi cấu hình. So schema, giá và test phù hợp. Đọc khả năng từng model; không chuyển nguyên payload giữa các provider.

## Seedance 2.0 Và Fast: Ghi Chú Có Nguồn

Snapshot docs cho thấy ID `bytedance/seedance-2` và `bytedance/seedance-2-fast`, submit qua jobs API. Ba mode first-frame, first/last-frame và multimodal reference loại trừ nhau. Không ghép `first_frame_url`/`last_frame_url` với bất kỳ `reference_*` nào. Docs mô tả tối đa 9 ảnh, 3 video, 3 audio; kiểm tra thêm giới hạn file và duration ở schema. Native audio có default, nên đặt rõ nếu được schema cho phép. Với reference video, billing có thể tính cả tổng giây reference và output, theo rate riêng; `duration=-1` tính theo thời lượng sinh thực. ([Seedance](https://docs.kie.ai/market/bytedance/seedance-2), [Fast](https://docs.kie.ai/market/bytedance/seedance-2-fast))

Các tên trường trong snapshot: `reference_image_urls`, `reference_video_urls`, `reference_audio_urls`, `return_last_frame`, `generate_audio`, `resolution`, `aspect_ratio`, `duration`. Không suy ra 720p/12s được hỗ trợ chỉ vì có những tên trường đó.

## Upload

API upload dùng base riêng `https://kieai.redpandaai.co`, cùng bearer. Stream local file: `POST /api/file-stream-upload`, multipart fields `file`, `uploadPath`, optional `fileName`. Có thêm base64 và URL upload. Lấy `data.downloadUrl` để điền vào field model đã xác minh. Dùng tên version/UUID mới vì trùng filename có thể overwrite và cache. Upload miễn phí theo docs snapshot, file xóa sau 24h; giới hạn model vẫn áp dụng dù upload thành công. ([Upload](https://docs.kie.ai/file-upload-api/quickstart))

Video lớn nên stream thay vì base64; data URL làm tăng dung lượng. Không đặt `Content-Type: multipart/form-data` thủ công khi thư viện phải tạo boundary. Kiểm tra body `code` và success flags được tài liệu mô tả. Không dùng path local, URL local/localhost hoặc link cần session đăng nhập làm reference remote.

## Submit Và Poll

Chỉ nếu schema chọn endpoint này:

```json
{
  "model": "ID_FROM_CURRENT_CATALOG",
  "input": {
    "prompt": "PROMPT_FOR_THE_APPROVED_SHOT"
  }
}
```

Đây là cấu trúc minh họa, chưa đủ chạy: bổ sung field bắt buộc từ schema, không paste literal placeholder. `callBackUrl` chỉ dùng khi có HTTPS receiver hoạt động và bảo mật; không điền URL ví dụ.

- `POST /api/v1/jobs/createTask`; kiểm tra body `code=200` và `data.taskId` trước tuyên bố đã submit.
- `GET /api/v1/jobs/recordInfo?taskId=...`; `waiting`, `queuing`, `generating` chưa hoàn thành; `success` hoặc `fail` là terminal.
- Poll read-only ban đầu 2-3 giây, tăng backoff có jitter; deadline local theo việc đang làm. Video có thể lâu hơn 10 phút. Lưu taskId để resume khi hết deadline.
- Đọc `data.response` nếu là parsed object, fallback parse `data.resultJson` bằng JSON parser. `resultUrls` là media; `lastFrameUrl` là still phụ trợ.
- `param` là JSON string và `param.input` có thể thêm một JSON string; parse đúng tầng để đối chiếu payload.
- `creditsConsumed` nếu có là actual task debit. Giá thiếu không được hiểu thành 0. File generation có retention 14 ngày theo docs; tải/lưu vào output khi task xong và môi trường cho phép. ([Task Details](https://docs.kie.ai/market/common/get-task-detail))

Callback receiver phải xác minh theo hướng dẫn webhook security hiện tại, deduplicate theo taskId, xử lý retry và recheck qua recordInfo khi cần. Callback báo success chưa thay được QA file.

## Lỗi Và Tần Suất

HTTP 200 có thể chứa business error; luôn kiểm tra body trước `data`. `401`: credential; `402`: credit; `422`: schema/task; `429`: rate; `433`: sub-key limit; `455`: availability. Read `msg/failCode/failMsg` vì ý nghĩa cụ thể tùy endpoint. Không retry vô hạn hay tự chuyển model.

Theo skill `kie-models`, snapshot quota discovery/schema/price/success-rate dùng chung 1 request/s, createTask 20/10s, recordInfo 10/s/taskId; recheck limits khi chạy. Fetch catalog một lần, lọc local; chừa khoảng cách giữa discovery calls.

GET lỗi mạng/429 có thể retry có giới hạn. POST timeout có khả năng đã tạo billable job: xem [credits-and-recovery.md](credits-and-recovery.md), không dùng cơ chế retry GET cho POST.

Ghi JSON bằng parser/file, không pipe raw response qua `echo` trong zsh vì escape có thể bị đổi. Không bật curl verbose khi header chứa key, không truyền payload qua shell interpolation của prompt chưa escape.
