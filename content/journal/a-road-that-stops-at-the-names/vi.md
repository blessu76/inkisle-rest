---
title: Con đường dừng lại trước tên vùng biển
description: Trên hải đồ của Inkisle, con đường rời một vùng biển chạy thẳng lên xuyên qua chính tiêu đề của vùng biển ấy. Chúng tôi cho đường hành trình lịch sự lùi ra sau cái tên, và thêm một phép thử điểm ảnh để canh nó.
slug: a-road-that-stops-at-the-names
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, hải đồ, hành trình, thứ tự vẽ, tương phản
image_alt: Một đường hành trình chấm chấm đi từ hòn đảo lên tới tiêu đề vùng biển và dừng ngay trước các chữ.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

Hải đồ của Inkisle là một con đường dài gồm các màn gom thành từng vùng biển. Mỗi vùng biển có một tiêu đề ở trên cùng. Một đường hành trình rời hòn đảo trên cùng của một vùng biển và chạy thẳng lên, và trên chiếc điện thoại hẹp, đường ấy chạy xuyên ngay qua tên vùng biển. Cái tên vẫn đọc được — các chữ được vẽ đè lên — nhưng đường chấm chấm lộ ra qua khe giữa các chữ trông như một lỗi, và đúng là một lỗi. Inkisle đang được phát triển cho iOS.

## Thực ra sai ở đâu

Tiêu đề vốn đã được vẽ phía trên đường hành trình theo thứ tự lớp, nên đây không phải trường hợp con đường che chữ. Vấn đề là tiêu đề không có nền: hầu hết đầu mục vùng biển nằm trên một tấm giấy nhỏ, còn loại trơn thì không, nên con đường lộ ra quanh mỗi chữ. Đường hành trình rời một vùng biển đi lên từ hòn đảo cao nhất của vùng ấy và cắt ngang đầu mục, điều xảy ra ở bề rộng điện thoại tại những vùng biển cụ thể như 22, 2-3, 5-4 và 14-4.

## Cách sửa

Chúng tôi đo chỗ của tiêu đề bằng đúng phông chữ, cỡ và lề hai bên mà đầu mục dùng, chừa một khoảng đệm nhỏ, rồi xóa đường hành trình bên trong chỗ đó. Các hòn đảo không bị đụng tới; chỉ đường hành trình được vẽ vào lớp riêng, và mỗi chỗ đo được khoét khỏi lớp ấy với viền mềm, nhòe, nên đường mờ dần ngay trước các chữ thay vì bị cắt phựt. Khi thẻ câu chuyện mở ra, đầu mục bị ẩn, nên lúc đó không cần khoét. Không có gì khác ở đầu mục — màu sắc, tấm giấy ở các vùng biển giấy, vị trí — thay đổi.

## Phép thử

Giờ có một phép thử kiểm tra điều này trực tiếp. Với một số vùng biển và hai bề rộng, nó xác nhận tiêu đề "đã hoàn thành" nằm trong chỗ được khoét, và ở những vùng biển nơi đường hành trình đi dưới tiêu đề, nó vẽ cùng số điểm ảnh hai lần, có và không có con đường, và đòi hỏi không có điểm ảnh nào khác nhau bên dưới các chữ. Trước khi sửa, con số ấy khác không; sau khi sửa, nó bằng không. Thay đổi được làm trên tuyến chính hiện tại, nên bản sửa nằm trên mã mới nhất.

## Điều chúng tôi chưa kiểm

Bản sửa chỉ được xem bằng ảnh dựng thử, nơi phông chữ là ô vuông, ở hai bề rộng và hai ngôn ngữ. Trên màn hình rộng (iPad nằm ngang), đường hành trình đi vòng sang bên tiêu đề; chúng tôi xác nhận bố cục đó vẫn qua phép thử riêng của nó nhưng không chụp lại. Ở bề rộng rất hẹp (320), một tiêu đề tiếng Anh gãy thành hai dòng vẫn có thể chạm mép hòn đảo trên cùng; bố cục đó có trước thay đổi này và nằm ngoài phạm vi ở đây. Chúng tôi chưa xem trên điện thoại thật.

## Câu hỏi thường gặp

### Vì sao có một đường chấm chấm vắt qua tên vùng biển trên hải đồ Inkisle?

Đường hành trình rời một vùng biển đi lên từ hòn đảo trên cùng và cắt ngang đầu mục, và đầu mục trơn thì không có nền để che nó. Giờ đường ấy được xóa tại chỗ tiêu đề nằm.

### Các hòn đảo có dịch chuyển không?

Không. Chỉ cách vẽ đường hành trình thay đổi; vị trí đảo, màu sắc và bản thân đầu mục vẫn như cũ.
