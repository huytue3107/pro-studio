# Credit, Chi Phí Và Khôi Phục

## Ước Tính Trước Khi Chạy

Tra giá đúng model, resolution, duration, mode và audio configuration hiện tại. Giá trên catalog là estimate; không hardcode conversion credit sang USD/VND nếu chưa có nguồn và thời điểm.

Tách chi phí: still preview, test clip, final clips, reference seconds, upscale, lip-sync/audio và các lần thử. Cho user thấy total hoặc range và số attempt. Dùng ngân sách/authorization đã có; yêu cầu tạo một video không cho phép tạo batch lớn hoặc retry vô hạn. Không hỏi lại khi cấu hình và chi phí vẫn đúng phạm vi đã chốt.

Với mode reference video tính phí theo cả input/output, áp dụng công thức từ giá hiện tại:

```text
estimated_total = preview_cost + test_cost
                + sum(segment_rate * billable_seconds_for_that_segment)
                + postprocessing_cost
```

`billable_seconds` lấy từ quy tắc model, có thể bao gồm tổng reference duration, output, rounding, minimum và rate tier. Không tự dùng công thức “giá/giây * output” cho mọi model. Khi `duration=-1` hoặc pricing chưa đủ chi tiết, ghi độ bất định và không tự hứa một giá chính xác.

Kiểm tra balance ngay trước task nếu số dư có thể đã đổi. Credit đủ không chứng minh model hỗ trợ hoặc preview đã được duyệt. `402` cần báo thiếu credit; không đổi sang model khác/hạ chất lượng âm thầm.

## Credit Thực Đã Dùng

Ưu tiên `recordInfo.data.creditsConsumed` của từng task. Số 0 là giá trị thực, `null`/missing là chưa rõ. Bao gồm các attempt fail nếu có debit; không mặc định fail miễn phí hay đã hoàn tiền. ([Task Details](https://docs.kie.ai/market/common/get-task-detail))

Ledger lưu: timestamp, purpose, shot/version, model, taskId, estimate, actual debit, state và evidence. Không ghi key. Phân biệt credit KIE với quota Codex, chi phí image tool khác hoặc công cụ lookup.

Số dư trước trừ sau chỉ là đối chiếu tài khoản; có thể bị ảnh hưởng top-up, refund hay task khác. Chỉ dùng để gán chi phí task khi có bằng chứng reconciliation đủ. Task chưa rõ debit không biến thành 0.

Trả lời câu “video vừa rồi tốn bao credit” theo:

- Actual đã xác nhận từ task; tổng những task nào.
- Estimate riêng cho phần chưa có debit.
- Pending/unknown nếu còn task timeout hoặc record thiếu.

Không nói đã tiêu credit chỉ vì đã soạn prompt hoặc tạo preview ngoài KIE.

## Timeout Và Duplicate Jobs

POST không nhận response/taskId có ba khả năng: chưa gửi, bị từ chối, hoặc đã nhận mà response mất. Giữ trạng thái `submission_unknown`; không tự resend.

Lưu submission time, model, payload fingerprint, request ID nếu có và response/error được redacted. Nếu có taskId, polling read-only tiếp tục theo chính ID đó. Nếu thiếu taskId, đối chiếu history/account UI hoặc API recovery được tài liệu hỗ trợ; không tự bịa list/history endpoint và không giả định idempotency key được hỗ trợ.

Một `5xx`, network reset hay local timeout không đủ chứng minh create chưa chạy. Chỉ resubmit khi có bằng chứng lần trước không tạo job, hoặc user cho phép attempt mới sau khi biết rủi ro duplicate và chi phí. Reconciliation cần external access thì chuẩn bị evidence trước khi hỏi thông tin thiếu.

Polling timeout không hủy remote task và không hoàn tiền. Báo task đang chưa rõ/pending, lưu để tiếp tục. Chỉ dùng cancel endpoint nếu model có tài liệu và user đã yêu cầu/cho phép.

## Retry Có Giới Hạn

| Tình huống | Cách làm |
|---|---|
| GET lỗi mạng hoặc 429 | Backoff/jitter, giới hạn thời gian và retry |
| 401 | Kiểm tra credential scope, không spam |
| 422 | Sửa theo schema/message, không gửi cùng body nhiều lần |
| 402 | Báo balance/giá, chờ top-up nếu cần |
| 433 | Kiểm tra sub-key limit riêng với account balance |
| 455/provider unavailable | Báo availability; đổi model chỉ khi được phép |
| Terminal fail | Lưu failCode/failMsg/debit, quyết định retry theo nguyên nhân |
| POST timeout | Reconcile trước, không tự resend |
| Provider content refusal | Báo đúng lý do, hỗ trợ thay brief hợp lệ, không bypass |

Lỗi do hệ thống/API khác với lỗi creative QA. Video success nhưng sai mặt cần QA fix có phạm vi, không được nói API fail rồi tự chạy nhiều attempt tốn credit.
