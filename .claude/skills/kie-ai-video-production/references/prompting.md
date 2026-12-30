# Prompt Và Điều Khiển Cảnh

## Cấu Trúc

Brief tiếng Việt là source of truth. Prompt tiếng Anh có thể phù hợp một model, nhưng không tự dịch chữ tiếng Việt cần xuất hiện trong ảnh/video. Không có một ngôn ngữ tốt nhất cho mọi model; kiểm tra tài liệu và kết quả.

Viết từng shot theo: mode/reference role, subject identity, scene, action theo thời gian, camera/framing, lighting/material, constraints, kết thúc. Dùng động từ quan sát được và nhịp vừa đủ; tránh nhiều hành động xung đột trong clip ngắn.

Control kỹ thuật dùng field schema thay vì chỉ ghi “720p, 12s” trong prompt. `negative_prompt`, seed, camera-fixed, strength, mask là tùy model; không thêm field không có. Nếu không có negative field, viết constraints ngắn trong prompt.

Reference syntax như `@Image1`, `@Video1`, `character1` chỉ dùng khi docs model mô tả; thứ tự URL cần map đúng. Không coi nhãn tự đặt là token API đặc biệt.

## Image-To-Video

Ví dụ creative direction cho một shot, adapt với ảnh thật và schema:

```text
Animate the supplied approved portrait as the visual source for this shot.
An adult woman stands in a bright living room, wearing the exact outfit in the image.
She turns her head gently toward the window, then returns her gaze toward camera.
Her shoulders move naturally with breathing; fabric and loose hair strands move subtly.
Static eye-level medium shot, soft daylight, stable facial proportions.
Preserve her eye spacing, nose, lips, jawline, skin tone and outfit details.
End with a relaxed expression and the original framing.
Avoid identity blending, hand deformation, sudden cuts and camera shake.
```

Không thêm orbit, push-in và fixed camera cùng lúc. Nếu chân dung crop ngang vai, body động tác toàn thân cần reference/bố cục mới trước generation.

## Thay Hai Người Trong Video Mẫu

```text
Use the reference video for the sequence of actions, actor positions,
interactions, camera movement and scene timing.
Replace source Actor_A with the adult person in approved identity reference A.
Replace source Actor_B with the adult person in approved identity reference B.
Maintain distinct identities through head turns, close-ups and occlusions.
Actor_A wears [approved outfit description]; Actor_B wears [approved outfit description].
Keep the source setting, lighting direction, background objects and choreography.
Do not derive either replacement face from the source actors.
Use [object reference] for the handbag shape, handles, color and branding placement.
Preserve natural anatomy, original body scale and floor contact.
```

Nội dung trong ngoặc phải thay bằng chi tiết thực. Prompt này chỉ thích hợp khi model có input video và identity/reference phù hợp; nếu không thì cần workflow khác, không submit như thể hỗ trợ.

## Outfit Transition

```text
At the start she wears Outfit_1 from approved frame A.
During [source timestamp interval], follow the exact source clothing-change gesture.
The visible intermediate clothing layer is [approved description].
After the transition she wears Outfit_2 from approved frame B.
Keep the same adult face and hairstyle throughout.
The handbag remains [approved object description] whenever it appears.
Maintain her scale relative to the room and the original camera perspective.
```

Một prompt toàn clip không đủ khi chuyển outfit xảy ra qua nhiều cut. Tách shot, đặt frame reference theo state và ráp theo source timeline.

## Infographic / Dashboard

Các hiệu ứng glow, scanline, data stream có thể tạo hoặc animate riêng. Nếu mọi chữ/số/layout phải y nguyên, giữ ảnh/layer chữ gốc và animate overlay/mask trong hậu kỳ; không cho model repaint toàn infographic.

Ví dụ animation direction: activate panels trái sang phải; KPI gauge glow trước, numbers reveal sau, icon pulse nhẹ, cuối clip viền sáng đồng bộ. Nền chạy chậm, chữ nằm ổn định và không bị particle che. Digital count-up không được đổi số cuối; intermediate values chỉ xuất hiện nếu user cho phép.

Thương hiệu/logo/chữ kỹ thuật phải dùng asset gốc khi có. Effects không vượt vùng chữ; preview tại reveal start/end và xem video để bắt morph giữa frame. Không hứa text-perfect chỉ bằng negative prompt.

## Negative Constraints Theo Lỗi

Chọn những lỗi liên quan nhất: identity drift, source-face blending, altered facial proportions, wardrobe inconsistency, object substitution, scale mismatch, hand deformation, temporal flicker, extra actors, layout shifts, warped text, excessive glow, abrupt camera moves.

Không nhồi hàng trăm keyword hoặc negative mâu thuẫn với action. “No motion blur” không phù hợp footage chuyển động có blur tự nhiên; “no expression change” không phù hợp muốn giữ diễn xuất nguồn.

## Sửa Sau Preview

1. Mô tả lỗi ở đúng shot/timestamp với source/reference cạnh nhau.
2. Xác định ảnh input hay motion model gây lỗi.
3. Sửa reference/region đúng nguyên nhân; tránh regenerate cả project.
4. Giữ prompt và version cũ để so; thay một biến quan trọng mỗi test.
5. Nêu rõ phần sửa và trình bày lại frame/clip tương ứng.

Nếu khuôn mặt liên tục drift khi giữ motion, ưu tiên workflow edit/composite có control thay vì lặp prompt “exact same face” mạnh hơn. Nếu text/logo liên tục sai, chuyển sang asset compositing.
