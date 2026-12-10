---
title: Android chưa có đám mây
description: Trên iOS, Inkisle lưu tiến trình trong iCloud. Trên Android, cùng đoạn mã ấy chỉ dựa vào thiết bị, và bảng xếp hạng vẫn ẩn cho tới khi bộ công cụ chung có đường đi cho Android.
slug: no-cloud-on-android-yet
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, bảng xếp hạng
image_alt: Hai đường viền điện thoại, một nối vào đám mây và một đứng một mình, bên cạnh khung bảng điểm trống.
copy_review: quill 2026-12-11
---

Inkisle lưu tiến trình bằng một đoạn mã chung duy nhất. Trên iOS, đoạn mã ấy trao cho trò chơi một kho lưu dựa trên iCloud, nên tiến trình, lựa chọn ngôn ngữ và tên gọi, và số Ink miễn phí đi theo cùng một tài khoản Apple sang thiết bị khác. Trên Android, cùng lời gọi ấy trả về một kho lưu giữ mọi thứ trong điện thoại. Chúng tôi đang phát triển Inkisle cho cả iOS lẫn Android.

Bảng xếp hạng cũng theo cùng khuôn mẫu. iOS gửi điểm qua Game Center. Trên Android, mã yêu cầu một nơi nhận điểm và nhận được một nơi không làm gì cả, còn id ứng dụng Play Games và id bảng vẫn trống, nên màn hình bảng xếp hạng vẫn ẩn thay vì hiện một nút không thể hoạt động.

Đây là điểm dừng có chủ đích, không phải lỗi chỉ cần sửa trong ứng dụng. Android có thể dùng lại cùng khóa lưu và cùng quy tắc hợp nhất khi bộ công cụ chung có đường đi cho Android — một phương án chúng tôi đang xem xét là Saved Games của Google Play Games, lùi về kho lưu thiết bị khi chưa đăng nhập hoặc điện thoại ngoại tuyến. Việc này vẫn đang được xem xét, chưa chốt, và cho tới lúc đó, tiến trình Android ở lại trên thiết bị.

## Câu hỏi thường gặp

### Cần gì để Android mang tiến trình qua lại giữa các điện thoại?

Bộ công cụ chung cần có đường đám mây cho Android giữ nguyên khóa lưu và quy tắc hợp nhất; cho tới lúc đó Android chỉ giữ tiến trình trên thiết bị.

### Vì sao Android thiếu bảng xếp hạng?

Id ứng dụng Play Games và id bảng đang trống, nên mã ẩn mục đó thay vì hiện một nút chết.
