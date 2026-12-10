---
title: Một tuyến đường dừng ở tiêu đề
description: Trên hải đồ, một đường tuyến đi xuyên qua tiêu đề của vùng biển. Chúng tôi cắt ngắn để đường đứt ngay trước chữ.
slug: a-route-that-stops-at-the-title
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, hải đồ, vẽ, giao diện
image_alt: Một đường tuyến chấm chấm đi lên từ một hòn đảo và dừng ngay trước tiêu đề, rồi hiện lại phía trên nó.
copy_review: quill 2026-12-08
---

Trên hải đồ Inkisle, mỗi vùng biển có một tiêu đề ở trên, và một đường tuyến chấm chấm dẫn ra khỏi vùng biển tới vùng tiếp theo. Ở vài vùng biển, tuyến đi thẳng lên xuyên qua tiêu đề, nên các chấm cắt ngang chữ. Chúng tôi vẽ tiêu đề phía trên đường, nhưng tiêu đề không có nền, nên đường vẫn lộ ra giữa các chữ cái. Chúng tôi đang phát triển Inkisle cho iOS.

Cách sửa đo tiêu đề bằng đúng kiểu chữ, tỉ lệ chữ và chiều rộng mà hải đồ dùng, rồi vẽ tuyến vào một lớp riêng và khoét đúng hình dạng đó ra khỏi lớp với viền mềm. Các hòn đảo giữ nguyên, và tuyến giờ đứt ngay trước tiêu đề rồi tiếp tục phía trên. Khi thẻ câu chuyện của một vùng biển mở ra và tiêu đề bị ẩn, vết khoét cũng không được vẽ.

Một bài kiểm thử vẽ từng vùng biển ở chiều rộng điện thoại 320, 375 và 440 pixel logic bằng tiếng Hàn và tiếng Anh. Ở chỗ tuyến đi dưới một tiêu đề, nó vẽ cùng một điểm hai lần — một lần ẩn tuyến và một lần hiện tuyến — và các pixel dưới tiêu đề phải trùng khớp. Bài kiểm thử thất bại trên mã cũ và giờ đã đạt, cùng tám bài kiểm thử hải đồ liên quan vẫn đạt.

## Câu hỏi thường gặp

### Vì sao tuyến lại cắt ngang tiêu đề?

Tiêu đề được vẽ phía trên đường nhưng không có nền, nên các chấm lộ ra giữa các chữ cái.

### Giờ sửa thế nào?

Tuyến được vẽ vào lớp riêng và hình dạng của tiêu đề được khoét khỏi lớp đó bằng viền mềm.
