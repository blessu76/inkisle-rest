---
title: Chuyển sang Flutter mới qua một cổng duy nhất
description: Inkisle chạy trên một bộ kit ứng dụng dùng chung. Khi chuỗi công cụ chuyển sang Flutter 3.50.1, chúng tôi không nâng cấp rồi cầu mong. Chúng tôi đặt một tiêu chí nghiệm thu duy nhất và để thay đổi của kit đi kèm.
slug: moving-to-flutter-3-50-in-one-gate
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, Flutter, bộ kit ứng dụng, nâng cấp, kiểm thử
image_alt: Hai tờ giấy xếp chồng, tờ dưới ghi tên phiên bản cũ, và một đường cổng dày duy nhất chạy ngang cả hai.
copy_review: quill 2026-12-11
---

Inkisle không phải một cơ sở mã đứng một mình. Trò chơi nằm trên một bộ kit ứng dụng dùng chung mà nhiều ứng dụng sử dụng, và bộ kit ấy lại nằm trên chính Flutter. Khi chuỗi công cụ dịch chuyển, mọi thứ bên trên cũng dịch theo, và phần rủi ro không bao giờ là số phiên bản — mà là thứ âm thầm thay đổi bên dưới. Chúng tôi đang phát triển Inkisle cho iOS và Android.

Vì vậy chúng tôi buộc hai bước dịch chuyển vào nhau thay vì làm từng cái một. Việc nâng lên Flutter 3.50.1 và một thay đổi của bộ kit cùng bị ràng buộc vào một bộ tiêu chí nghiệm thu: cổng xanh đạt, bảng biệt danh hiển thị đúng ở cả chế độ sáng và tối, một bản dựng ghi đè bản lưu của bản dựng cũ mà không mất tiến độ, và gói phát hành Android đạt kiểm tra trên các tệp dấu chấm. Một danh sách, kiểm một lần, trước khi bất kỳ bước nào được tính là xong.

Chúng tôi bắt đầu từ hai trạng thái đã biết chứ không phải phỏng đoán. Một nhánh là cặp cũ hơn — bản dựng 24 trên kit 0.5.0. Nhánh kia là bản dựng đã qua một vòng TestFlight trên bộ kit mới hơn, bộ mang iCloud và Game Center. Chọn giữa hai nhánh mới là quyết định thật; các số phiên bản chỉ mô tả nó.

## Cổng thực sự bắt được gì

Ở lượt đầu, chúng tôi xác thực ứng viên bằng cách chạy phân tích Dart và dựng cho trình mô phỏng iPhone 375pt, nơi chúng tôi lưu một biệt danh và một thành tích đối đầu rồi đọc lại. Đó chính là kiểu kiểm tra mà một lần nâng phiên bản thường phá vỡ trong im lặng — không phải khâu biên dịch, mà là những thứ nhỏ được ghi nhớ. Ý nghĩa của một cổng duy nhất là lỗi được tìm thấy ở một nơi, trong một khoảnh khắc, thay vì lộ ra vài ngày sau như một bản lưu không tải được.

Chúng tôi viết điều này khi kiểm tra còn đang chạy, nên nói thẳng: tiêu chí đã đặt, các lượt đầu đã xanh, và hai mục cuối — trường hợp ghi đè bản lưu và kiểm tra gói Android — còn phải xác nhận trước khi gọi là xong. Chúng tôi thà công bố cổng đúng như nó đang là hơn là loan báo một phiên bản chưa chứng minh xong.

## FAQ

### Vì sao nâng Flutter và bộ kit cùng lúc?

Vì rủi ro nằm ở thứ thay đổi bên dưới, không ở số phiên bản. Một cổng nghiệm thu duy nhất bao cả hai bước cùng lúc.

### Cổng kiểm tra những gì?

Cổng xanh, bảng biệt danh ở chế độ sáng và tối, bản lưu cũ có trụ được với bản dựng mới không, và kiểm tra tệp dấu chấm của gói Android.
