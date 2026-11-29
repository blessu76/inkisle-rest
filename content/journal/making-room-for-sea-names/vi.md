---
title: Chừa chỗ cho tên vùng biển
description: Trên hải đồ hẹp, đường chấm hiện xuyên qua chữ của một số tên vùng biển. Tuyến đường giờ ngắt một đoạn vừa với kích thước tiêu đề.
slug: making-room-for-sea-names
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, hải đồ, thiết kế bản đồ, tên vùng biển, kết xuất
image_alt: Hai dấu mốc đảo nối với nhau bằng đường chấm ngắt quãng quanh những nét tượng trưng cho tiêu đề vùng biển.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Trên hải đồ Inkisle, một tuyến đường nối các màn chơi. Khi màn hình hẹp, đường ra khỏi một vùng biển đôi khi đi ngay sau tên vùng biển đó. Chữ vốn đã được vẽ bên trên tuyến đường, nhưng các dấu chấm vẫn lộ ra giữa những chữ cái.

Chúng tôi đang phát triển Inkisle cho iOS.

## Khoảng trống vừa với tiêu đề

Hải đồ đo tiêu đề bằng đúng kiểu chữ, tỉ lệ và chiều rộng khả dụng dùng để vẽ chữ. Phần tương ứng trên lớp tuyến đường được xóa với mép bo mềm. Đảo và mặt nước vẫn hiện trong khoảng trống, còn tuyến đường tiếp tục ở phía bên kia tiêu đề.

## Tìm các điểm ảnh còn sót

Trong bài kiểm thử widget, chúng tôi vẽ cùng một vùng trên hải đồ bằng đường liền rồi bằng đường chấm. Chúng tôi so sánh các điểm ảnh dưới tiêu đề ở chỗ tuyến đường sẽ đi qua. Bài kiểm thử dùng tiếng Hàn và tiếng Anh ở chiều rộng 320, 375 và 440 điểm ảnh. Nó kiểm tra hình vẽ trong bố cục thử nghiệm. Việc đọc hải đồ trên điện thoại cầm tay cần được kiểm tra riêng.

## Câu hỏi thường gặp (FAQ)

### Hải đồ thay đổi ở điểm nào?

Tuyến đường chừa một khoảng trống quanh tiêu đề vùng biển. Ở đó vẫn nhìn thấy đảo và mặt nước.

### Bài kiểm thử widget kiểm tra những chiều rộng nào?

Bài kiểm thử kiểm tra 320, 375 và 440 điểm ảnh ở cả tiếng Hàn và tiếng Anh.
