---
title: Vì sao trang cửa hàng ghi «từ 16 tuổi trở lên»
description: Chúng tôi đặt thông báo độ tuổi của Inkisle ở mức từ 16 tuổi trở lên và ghi lại, dựa trên mã nguồn, ứng dụng thu thập gì và không thu thập gì. Không có máy chủ của nhà phát triển, không phân tích, không SDK quảng cáo; ô nhập tự do duy nhất là biệt danh.
slug: why-the-store-page-says-sixteen-plus
lang: vi
translation_of: en
category: making-of
keywords: Inkisle, xếp hạng độ tuổi, quyền riêng tư, thu thập dữ liệu
image_alt: Một tờ giấy có dấu 16+ lớn, bên cạnh là ba khay nhỏ trống ghi tài khoản, phân tích và quảng cáo.
copy_review: quill 2026-12-11
---

Inkisle là một trò chơi êm đềm về đảo và mực, nhưng êm đềm không quyết định thông báo độ tuổi. Trang cửa hàng phải trả lời trò chơi này dành cho ai, và câu trả lời đó phải chịu được đồng thời các quy định về quyền riêng tư trẻ em của nhiều nước. Chúng tôi đặt thông báo ở mức từ 16 tuổi trở lên và dọn sạch mọi thứ chỉ về hướng ngược lại. Chúng tôi đang phát triển Inkisle cho iOS. Chưa có trang cửa hàng nào được đăng.

Ở phía mã nguồn, có rất ít thứ phải bỏ. Mười hai ngôn ngữ của ứng dụng chưa từng dùng các từ trẻ em, thiếu nhi hay gia đình, nên không màn hình nào phải viết lại — chúng tôi chỉ thêm một dòng nêu độ tuổi, ở mọi ngôn ngữ. Phần mô tả cửa hàng thì ngược lại: có một dòng nghiêng về mục dành cho trẻ em, chúng tôi đổi thành nói rõ rằng trò chơi không dành cho trẻ em và không chọn mục dành cho trẻ em.

## Ứng dụng thu thập gì và không thu thập gì

Chúng tôi ghi lại các câu trả lời dựa trên mã nguồn chứ không dựa vào trí nhớ, vì biểu mẫu cửa hàng hỏi theo kiểu có hoặc không. Không có dữ liệu nào đi đến một máy chủ do chúng tôi vận hành. Trong ứng dụng không có tài khoản, không đăng nhập, không SDK phân tích, không SDK quảng cáo và không SDK báo lỗi. Các mã định danh mà kẻ theo dõi nhắm tới — mã quảng cáo và các mã thiết bị khác nhau — hoàn toàn không được đọc.

Thứ thực sự có thì ít. Biệt danh bạn nhập cho bảng điểm là văn bản tự do từ hai đến mười hai ký tự, được lưu trên thiết bị và, nếu bật iCloud, vào kho iCloud riêng tư của chính bạn, không phải của chúng tôi. Trên iOS, bảng điểm chỉ gửi điểm số đến Game Center; biệt danh không bao giờ đi kèm. Thanh toán, nếu sau này có, do chính cửa hàng xử lý.

## Nhãn đi kèm phía sau

Apple và Google đều hỏi một biểu mẫu «bạn thu thập dữ liệu gì», và câu trả lời trung thực của chúng tôi là: gần như không có gì. Ghi lại điều đó chính là điểm mấu chốt — một danh sách ngắn ta bảo vệ được tốt hơn một đoạn văn ta không bảo vệ nổi. Hai chỗ có thể vẫn cần một bước độ tuổi về sau: biệt danh dạng văn bản tự do và bình luận, nếu trang web có ngày bật chúng. Chúng tôi đã ghi lại và không xây. Chúng tôi cũng ghi lại một câu hỏi còn để ngỏ: cách trả lời trên nhãn quyền riêng tư cho việc đồng bộ biệt danh qua iCloud và điểm Game Center vẫn chưa ngã ngũ, và phải đối chiếu với bảng điều khiển cửa hàng trước khi gửi bất cứ thứ gì.

## FAQ

### Inkisle có thu thập dữ liệu của tôi không?

Không có dữ liệu nào đi đến một máy chủ do chúng tôi vận hành. Không có tài khoản, phân tích hay SDK quảng cáo; biệt danh ở lại trên thiết bị của bạn hoặc trong iCloud của chính bạn.

### Vì sao từ 16 tuổi trở lên?

Chúng tôi đặt một mức tuổi tối thiểu duy nhất cho cả studio và ghi vào ứng dụng cùng mô tả cửa hàng, nên không màn hình nào ngụ ý trò chơi này dành cho trẻ em.
