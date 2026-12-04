---
title: Khi bàn chơi chạm mép trái
description: Bàn chơi trong trận của Inkisle trải tới sát mép màn hình. Chúng tôi kiểm tra xem thao tác kéo bắt đầu ở đó được chuyển đến đâu.
slug: when-the-board-meets-the-left-edge
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, bàn chơi, cử chỉ từ mép màn hình, điều khiển cảm ứng
image_alt: Một mũi tên màu san hô đi từ mép trái khung điện thoại đến khung chọn nét đứt trên mặt biển.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Khi bắt đầu kéo từ mép trái trong một trận Inkisle, bàn chơi cần nhận thao tác ấy. Trên các bố cục điện thoại đã thử, mép màn hình cũng thuộc vùng chơi. Kéo từ vùng biển trống có thể tạo một khung bao quanh các đảo cần chọn. Chúng tôi đang phát triển Inkisle cho iOS.

Trong các bài kiểm thử giao diện, chúng tôi vào trận từ hải đồ ở bố cục dọc rộng 375 và 320 pixel logic. Chúng tôi bắt đầu kéo từ phía trên, giữa và phía dưới mép trái bàn chơi. Bàn chơi nhận thao tác kéo và màn hình trận đấu vẫn mở sau khi nhấc ngón tay. Một bài kiểm thử riêng ở độ rộng 375 pixel logic xác nhận thao tác kéo từ biển trống tạo ra khung chọn.

Chúng tôi cũng kiểm tra rằng màn hình trận đấu đóng khi bài kiểm thử gửi yêu cầu quay lại cho ứng dụng. Các cử chỉ được kiểm tra bằng thao tác chạm mô phỏng. Phản hồi ở mép màn hình vẫn cần được kiểm tra trên iPhone thật.

## FAQ

### Kéo từ vùng biển trống sát mép trái thì sao?

Trong bài kiểm thử với độ rộng 375 pixel logic, bàn chơi hiện khung chọn và màn hình trận đấu vẫn mở.

### Đã kiểm thử ở những độ rộng màn hình nào?

Chúng tôi dùng bố cục dọc rộng 375 và 320 pixel logic.
