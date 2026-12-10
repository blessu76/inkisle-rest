---
title: Âm thanh đi theo công tắc im lặng
description: Chúng tôi đi hết đường đi của âm thanh và rung trong Inkisle mà không tìm thấy lỗi. Trên iPhone, âm thanh cố ý đi theo công tắc im lặng, và rung không có cài đặt riêng.
slug: sound-follows-the-silent-switch
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, âm thanh, rung, công tắc im lặng
image_alt: Một điện thoại với công tắc im lặng được bật, bên cạnh là biểu tượng loa nhỏ bị gạch chéo và một vạch rung nhẹ.
copy_review: quill 2026-12-08
---

Một người chơi nói với chúng tôi rằng âm thanh và rung đều mất dù cả hai đều bật. Trước khi thay đổi bất cứ điều gì, chúng tôi đi hết đường đi trong Inkisle — từ công tắc trong cài đặt, qua giá trị đã lưu, tới nơi một âm thanh được phát và nơi rung kích hoạt — và đường đi vẹn toàn từ đầu đến cuối. Chúng tôi không tìm thấy lỗi để sửa trong mã. Chúng tôi đang phát triển Inkisle cho iOS.

Trên iPhone, âm thanh dùng hạng mục âm thanh ambient, vốn cố ý đi theo công tắc im lặng: khi điện thoại ở chế độ im lặng, các hiệu ứng vẫn im. Đó là câu trả lời khả dĩ nhất cho “tôi bật âm thanh mà không nghe gì”, và là lựa chọn của sản phẩm, không phải lỗi. Rung là một cú chạm vừa duy nhất khi chiếm được một hòn đảo, luôn bật, không có cài đặt riêng.

Một khoảng trống chúng tôi có khép lại: dòng kích hoạt rung khi chiếm không có bài kiểm thử, nên một sửa đổi sau này có thể ngắt kết nối ấy một cách âm thầm. Giờ đã có. Việc rung có đáng có công tắc riêng không, và âm thanh có nên phớt lờ công tắc im lặng không, là những quyết định chúng tôi để ngỏ — cả hai đều đổi chữ trên màn hình cài đặt, nên đi cùng nhau.

## Câu hỏi thường gặp

### Vì sao không có âm thanh khi điện thoại ở chế độ im lặng?

Các hiệu ứng dùng hạng mục âm thanh ambient, vốn đi theo công tắc im lặng.

### Có cài đặt cho rung không?

Không. Đó là một cú chạm vừa khi chiếm, luôn bật, không có cài đặt riêng.
