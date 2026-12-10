---
title: Âm thanh đi theo công tắc im lặng
description: Một yêu cầu nội bộ khiến chúng tôi kiểm tra xem cài đặt âm thanh và rung của Inkisle có thật sự hoạt động không. Chúng tôi đi hết đường đi mà không tìm thấy lỗi. Trên iPhone, âm thanh cố ý đi theo công tắc im lặng, và rung không có cài đặt riêng.
slug: sound-follows-the-silent-switch
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, âm thanh, rung, công tắc im lặng
image_alt: Một điện thoại với công tắc im lặng được bật, bên cạnh là biểu tượng loa nhỏ bị gạch chéo và một vạch rung nhẹ.
copy_review: quill 2026-12-11
---

Một yêu cầu nội bộ đề nghị chúng tôi kiểm tra xem cài đặt âm thanh và rung của Inkisle có thật sự tới loa và động cơ rung không — kèm ghi chú rằng dù đã bật cài đặt, ở một số trò chơi vẫn như không có gì. Trước khi thay đổi bất cứ điều gì, chúng tôi đi hết đường đi trong Inkisle — từ công tắc trong cài đặt, qua giá trị đã lưu, tới nơi một âm thanh được phát và nơi rung kích hoạt — và đường đi vẹn toàn từ đầu đến cuối. Chúng tôi không tìm thấy lỗi để sửa trong mã. Chúng tôi đang phát triển Inkisle cho iOS.

Trên iPhone, âm thanh dùng hạng mục âm thanh ambient, vốn cố ý đi theo công tắc im lặng: khi điện thoại ở chế độ im lặng, các hiệu ứng vẫn im. Đó là câu trả lời khả dĩ nhất cho “tôi bật âm thanh mà không nghe gì”, và là lựa chọn của sản phẩm, không phải lỗi. Rung là một cú chạm vừa duy nhất khi chiếm được một hòn đảo, luôn bật, không có cài đặt riêng — nên trong Inkisle không có cài đặt rung nào có thể hỏng.

Một khoảng trống chúng tôi có khép lại: dòng kích hoạt rung khi chiếm không có bài kiểm thử, nên một sửa đổi sau này có thể ngắt kết nối ấy một cách âm thầm. Giờ đã có. Hai câu hỏi đã được chốt chứ không để ngỏ. Âm thanh vẫn đi theo công tắc im lặng — vì thế màn hình cài đặt đã ghi như vậy — và công tắc rung được xếp vào danh sách trước phát hành, để thêm cùng dòng chữ đó nếu sau này có.

## Câu hỏi thường gặp

### Vì sao không có âm thanh khi điện thoại ở chế độ im lặng?

Các hiệu ứng dùng hạng mục âm thanh ambient, vốn đi theo công tắc im lặng.

### Có cài đặt cho rung không?

Không. Đó là một cú chạm vừa khi chiếm, luôn bật, không có cài đặt riêng.
