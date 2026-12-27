---
title: Dòng đồng minh ném lỗi trên vùng biển cuối
description: Hồi 30 của Inkisle thêm liên minh. Khi các hồi mới nhập vào tuyến chính, một dòng nhỏ liệt kê đồng minh của bạn tra phe của người chơi sai cách và ném lỗi ngay khung hình đầu. Đây là bản sửa một dòng và vì sao nó lọt qua một cổng thử nghiệm xanh.
slug: the-ally-row-that-threw
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, liên minh, lỗi, máy, kiểm thử
image_alt: Hai hình hòn đảo thân thiện nối bằng một đường ngắn, cùng một dấu nhắc nhỏ phía trên.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

Hồi 30 là nơi Inkisle giới thiệu liên minh: khi hai phe thân thiết, các đảo của họ tính là một phe, và một màn có thể thắng bằng cách giữ nửa bàn cờ. Đưa các hồi mới lên tuyến chính nghĩa là luồn liên minh qua những phần đã có của trò chơi, và một trong những phần đó vỡ. Inkisle đang được phát triển cho iOS.

## Cái gì vỡ

Màn trận đánh giữ một dòng nhỏ cho biết phe nào thân thiết. Để điền dòng của một ghế, nó tra phe của ghế đó. Các ghế đánh số từ một, và ghế một là người chơi. Việc tra cho mọi ghế khác duyệt danh sách người chơi máy, nhưng ghế một không có người chơi máy đứng sau, nên hỏi theo cách thông thường phe của ghế một chẳng tìm thấy gì và ném lỗi ngay khung hình đầu tiên một bàn cờ được vẽ. Các màn của hồi này được dựng trên nhánh riêng, nơi chúng được kiểm, nhưng khi ghép với màn hình dùng chung thì lộ ra lỗ hổng.

## Bản sửa

Một dòng. Giờ trước khi duyệt người chơi máy, mã kiểm xem ghế đó có phải của người chơi không: nếu phải, nó trả thẳng phe của người chơi, và chỉ khi không phải mới duyệt người chơi máy. Hải đồ và luật hai người chơi không bị đụng tới, và các hồi cũ giữ nguyên hành vi.

## Vì sao cổng xanh không bắt được

Đây là phần trung thực. Nhóm có một cổng thử nghiệm xanh đã qua trên nhánh của chính hồi này và lại qua trên tuyến đã ghép, vậy mà lỗi vẫn tới màn hình dùng chung. Các thử nghiệm của cổng cho hồi mới chạy máy trò chơi trực tiếp, qua luật và bot, chứ không qua việc vẽ màn hình nơi dòng ấy nằm, nên dòng ném lỗi chưa từng được thử nghiệm chạy. Trong thay đổi này chúng tôi cũng không thêm thử nghiệm màn hình cho nó; bản sửa đến từ việc đọc mã trong lúc ghép. Đó là một giới hạn thật của những gì cổng canh giữ: nó phủ luật và cân bằng tốt, còn màn hình thì ít hơn.

## Điều chúng tôi chưa kiểm

Bản sửa được xác nhận nhờ tuyến đã ghép dựng được và các thử nghiệm luật của nó qua, chứ không phải bằng mở hồi 30 trên điện thoại. Chúng tôi cũng không thêm thử nghiệm lẽ ra bắt được lỗi ban đầu, nên cùng loại sai sót ấy có thể lọt qua lần nữa trên một đường màn hình. Chúng tôi ghi điều đó ở đây thay vì tuyên bố cổng giờ đã phủ nó.

## Câu hỏi thường gặp

### Điều gì gây ra lỗi ở hồi 30 của Inkisle?

Một dòng trên màn trận đánh tra phe của người chơi theo đúng cách nó tra phe của một người chơi máy, và người chơi không có người chơi máy đứng sau, nên nó ném lỗi ngay khung hình đầu.

### Có bị thử nghiệm bắt không?

Không. Luật của hồi này có được thử, nhưng dòng màn hình nơi lỗi nằm thì không được thử nghiệm chạy, nên một cổng xanh vẫn để nó lọt lên tuyến đã ghép.
