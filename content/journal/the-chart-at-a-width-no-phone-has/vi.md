---
title: Hải đồ ở một chiều rộng mà không điện thoại nào có
description: Inkisle không có bản web cũng không có chế độ nằm ngang, nên để kiểm tra hải đồ hoạt động thế nào trên màn hình rất rộng, chúng tôi vẽ nó trong một bài kiểm thử ở 1280 pixel và đọc các con số. Mã không đổi; một bài kiểm thử được thêm vào.
slug: the-chart-at-a-width-no-phone-has
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, hải đồ, bố cục, kiểm thử, màn hình rộng
image_alt: Một hải đồ rộng với một hàng hình đảo trải dài, và một đường lề nét đứt ở mỗi bên.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

Hải đồ của Inkisle được làm cho chiếc điện thoại cầm dọc bằng một tay, và đó cũng là hình dạng duy nhất mà ứng dụng phát hành: không có bản web, không có chế độ nằm ngang. Nên khi có câu hỏi về việc hải đồ trông thế nào trên màn hình rất rộng, những công cụ quen thuộc đều không dùng được — không có cửa sổ nào để mở nó. Chúng tôi trả lời bằng cách vẽ hải đồ trong một bài kiểm thử ở chiều rộng 1280 pixel và đọc các con số. Inkisle đang được phát triển cho iOS.

## Vì sao dùng bài kiểm thử

Một bài kiểm thử có thể bố trí màn hình ở bất kỳ kích thước nào, kể cả kích thước mà không thiết bị được hỗ trợ nào có. Chúng tôi đặt hải đồ ở 1280 nhân 900 pixel logic, nạp một bản lưu đã hoàn thành cả mười bốn vùng biển và dùng một phông chữ tròn đậm cho các nhãn. Chiều rộng đó rộng hơn mọi điện thoại và hơn cả một máy tính bảng cầm theo cách thường, nên nó thử thách bố cục gay gắt hơn một thiết bị thật. Cùng bài kiểm thử đó cũng chạy hải đồ ở 768 pixel, để cả hai được xem cạnh nhau.

## Điều chúng tôi thấy

Hai điều, cả hai đều về trường hợp rộng.

- **Các nút vẫn nằm trong.** Hải đồ xếp các màn chơi thành hàng với khoảng cách dọc cố định, nên trải chúng ra ngang không làm chúng chồng lên nhau hay bị cắt. Một kiểm tra số xác nhận rằng tâm của mỗi nút, cùng vùng chạm của nó, vẫn nằm trong hai mép trái và phải ở cả 1280 lẫn 768.
- **Các nút trải ra, chứ không đụng nhau.** Vì khoảng cách giữa các hàng không đổi, màn hình rộng chỉ cho cùng bố cục đó thêm chỗ ở hai bên. Không có gì trong ảnh chụp màn hình rộng bị chồng hay bị cắt.

## Điều chúng tôi thêm vào

Một tệp kiểm thử nhỏ với ba kiểm tra — hai kiểm tra số về giới hạn ở trên và một lần vẽ toàn bộ hải đồ ở 1280, bảo đảm mỗi nút được vẽ bằng một màu không phải trắng và không có gì ném ra lỗi. Không có so sánh bằng mắt với một ảnh đã lưu, vì một bộ số là đủ cho một bố cục không có hình vẽ cố định. Không có mã trò chơi nào thay đổi vì việc này, nên thay đổi chỉ là một bài kiểm thử.

## Điều chúng tôi chưa xác nhận

Phông chữ trong bài kiểm thử là một khối, nên nhãn tiếng Hàn và các nhãn phi Latinh khác hiện ra thành hình khối đặc trong ảnh chụp; chữ số và chữ Latinh là phông thật. Lần vẽ đó là bài kiểm thử, không phải cửa sổ thật, và chúng tôi chưa mở hải đồ trên máy tính bảng hay điện thoại thật ở chiều rộng này. Và những kiểm tra này không được đưa vào cổng chạy hằng ngày — trong môi trường kiểm thử, những ca nặng nhất chỉ chạy khi được yêu cầu, nên một thoái bộ ở bố cục rất rộng vẫn có thể lọt vào nếu không ai chạy chúng.

## Câu hỏi thường gặp

### Hải đồ của Inkisle có hoạt động trên màn hình rộng không?

Trong bài kiểm thử, bố cục của nó trải ra hai bên và vẫn nằm trong các mép trên màn hình rất rộng, nhưng Inkisle phát hành cho điện thoại cầm dọc, không có chế độ nằm ngang và không có bản web.

### Việc này có thay đổi mã trò chơi không?

Không. Nó thêm một bài kiểm thử vẽ hải đồ ở 1280 và 768 pixel; bản thân trò chơi không bị đụng tới.
