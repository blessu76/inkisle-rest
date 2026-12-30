---
title: Một nút bỏ qua đã biến mất
description: Trên bầu trời ban ngày sáng của phần mở đầu, nút bỏ qua của Inkisle trở nên tối và biến mất sau các đường tốc độ. Chúng tôi cho nó màu cố định chữ sáng trên nền tối và một bài kiểm tra ở năm thời điểm trong ngày.
slug: a-skip-button-that-vanished
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, mở đầu, nút bỏ qua, độ tương phản, giao diện
image_alt: Khung điện thoại với bầu trời ban ngày sáng, các đường tốc độ chạy ngang và một nút nhỏ rõ nét ở góc dưới vẫn đọc được trên chúng.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

Phần mở đầu của Inkisle hiện một bầu trời ngắn khi khởi động, và một nút bỏ qua xuất hiện ở một góc chốc lát sau. Nút đó lấy chữ và nền từ cùng bảng màu bầu trời mà phần mở đầu dùng — màu tiêu đề của bảng cho nhãn, và chính màu đó với độ mờ thấp cho nền. Chúng tôi đang phát triển Inkisle cho iOS.

Cách đó hiệu quả trên hầu hết bầu trời. Nhưng trên bảng màu ban ngày sáng, màu tiêu đề lại tối, nên nút trở thành chữ tối trên một tấm gần như trong suốt. Các đường tốc độ của phần mở đầu chạy ngay đó, và nhãn chìm vào chúng. Nút vẫn ở đó và vẫn chạm được; nó chỉ không còn nhìn thấy nữa.

Bản sửa khiến nút không còn theo bảng màu nữa. Nhãn giờ là màu trắng cố định 15 điểm, đậm, có bóng; tấm nền là đen 70 phần trăm, và giữ một viền trắng mảnh. Vùng chạm tối thiểu 88 nhân 48 pixel logic, nằm trên cùng của chồng lớp, và ở trong vùng an toàn tại góc dưới với lề nhỏ. Không điều nào thay đổi theo thời điểm trong ngày.

Một bài kiểm tra widget giờ kiểm nút ở năm thời điểm trong ngày — bình minh, buổi sáng, ban ngày, chạng vạng và ban đêm. Với mỗi thời điểm, nó xác nhận nhãn là chữ sáng trên nền tối, viền và kích thước đúng, nút ở lớp trên cùng và vẫn trong màn hình. Chúng tôi thêm bài kiểm tra này cùng với bản sửa.

## Câu hỏi thường gặp

### Vì sao nút bỏ qua của phần mở đầu biến mất?

Nó dùng màu tiêu đề của bảng màu bầu trời, vốn tối trên bầu trời ban ngày sáng, nên nhãn chìm vào nền và các đường tốc độ phía sau.

### Bản sửa có phụ thuộc vào thời điểm trong ngày không?

Không. Nút giờ dùng màu cố định chữ sáng trên nền tối, nên trông giống nhau ở mọi thời điểm.
