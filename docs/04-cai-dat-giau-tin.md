# 2.3. Xây dựng đoạn mã thực thi giấu tin

Quá trình thực thi giấu tin vào ảnh số được hiện thực hóa thông qua một chương trình Python sử dụng các thư viện hỗ trợ xử lý ảnh, mã hóa và tương tác dòng lệnh. Trong phần này, chúng ta sẽ phân tích cách xây dựng chương trình dựa trên các thư viện và hàm đã sử dụng.

## 2.3.1. Xử lý ảnh với thư viện Pillow

Pillow, phát triển từ thư viện Python Imaging Library (PIL), là thư viện mã nguồn mở phổ biến trong Python, chuyên dùng để xử lý hình ảnh. Pillow cho phép mở, đọc, ghi, chỉnh sửa và tạo mới ảnh số, từ thao tác ở mức pixel cơ bản đến các định dạng ảnh phức tạp.

Trước tiên, chương trình đọc và tải ảnh bằng Image.open(). Lúc này ảnh được biểu diễn dưới dạng một đối tượng Image của Pillow. Tiếp đó, phương thức convert("RGB") đưa ảnh về chế độ ba kênh màu Đỏ (R), Lục (G), Lam (B), mỗi kênh 8 bit giúp mọi ảnh đầu vào (kể cả ảnh có kênh trong suốt hoặc ảnh xám) đều có cùng một cấu trúc dữ liệu.

![Hình 2.7: Đoạn code mở ảnh chuyển sang RGB và lấy mảng điểm ảnh](../images/hinh-2-07.png)

*Hình 2.7: Đoạn code mở ảnh chuyển sang RGB và lấy mảng điểm ảnh*

Sau đó, phương thức tobytes() trả về toàn bộ giá trị điểm ảnh dưới dạng một chuỗi byte phẳng theo thứ tự R, G, B của từng pixel từ trái sang phải, từ trên xuống dưới. Số byte điểm ảnh bằng chiều rộng × chiều cao × 3, và đây cũng là số bit tối đa có thể giấu khi dùng 1 bit LSB cho mỗi byte.

Sau khi nhúng xong, Image.frombytes() dựng lại ảnh từ mảng byte đã sửa đổi, và save(..., format="PNG") ghi ảnh ra tệp.

![Hình 2.8: Đoạn code dựng lại ảnh từ mảng đã sửa và lưu PNG](../images/hinh-2-08.png)

*Hình 2.8: Đoạn code dựng lại ảnh từ mảng đã sửa và lưu PNG*

Nhờ khả năng truy cập chính xác đến từng byte điểm ảnh, Pillow là công cụ phù hợp để thực hiện kỹ thuật biến đổi trên bit LSB.

## 2.3.2. Đọc và xử lý dữ liệu dạng bit

Để nhúng vào các bit LSB, payload phải được biểu diễn dưới dạng chuỗi bit (0 và 1). Payload ban đầu có thể là một đoạn văn bản, một tệp dữ liệu hoặc một định dạng khác, nên cần bước tiền xử lý gồm hai giai đoạn: đổi payload về chuỗi byte, rồi đổi chuỗi byte thành danh sách bit.

- Văn bản được mã hóa thành byte bằng một bảng mã, thường là UTF-8 (message.encode("utf-8")), cho phép giấu cả tiếng Việt có dấu.
- Tệp dữ liệu (ảnh, tài liệu, tệp nén) được đọc ở chế độ nhị phân nên đã là chuỗi byte.

Mỗi byte được tách thành 8 bit, thường theo thứ tự từ bit cao đến bit thấp (MSB trước), để quá trình khôi phục ghép lại đúng thứ tự. Vì trong ảnh chỉ có một dòng bit liên tục, không có ranh giới rõ ràng, người nhận không biết phải đọc bao nhiêu bit. Do đó payload thường được gắn thêm tiêu đề độ dài ở đầu: một số nguyên cố định (ví dụ 4 byte) cho biết kích thước dữ liệu theo sau. Cấu trúc dữ liệu nhúng vào ảnh khi đó là:

```text
[ độ dài dữ liệu ][ dữ liệu (đã mã hóa) ]
```

Hai hàm cơ bản của chương trình là hàm đổi byte thành bit (tách từng byte bằng phép dịch bit và phép AND với 1) và hàm đổi bit thành byte (gom mỗi 8 bit bằng phép dịch trái và phép OR).

![Hình 2.9: Hàm chuyển byte thành bit](../images/hinh-2-09.png)

*Hình 2.9: Hàm chuyển byte thành bit*

![Hình 2.10: Hàm chuyển bit thành byte](../images/hinh-2-10.png)

*Hình 2.10: Hàm chuyển bit thành byte*

## 2.3.3. Mã hóa và bảo mật dữ liệu với AES

Để tăng cường bảo mật, thông điệp được mã hóa trước khi nhúng. Khi đó, ngay cả khi bị phát hiện và trích xuất, dữ liệu vẫn không đọc được nếu không có khóa. Thuật toán thường dùng là AES (Advanced Encryption Standard), một mã khối đối xứng với khóa 128, 192 hoặc 256 bit.

Một quy trình mã hóa an toàn gồm các thành phần sau:

- **Sinh khóa từ mật khẩu:** mật khẩu của người dùng không nên dùng trực tiếp làm khóa. Nó được đưa qua một hàm dẫn xuất khóa (KDF) như PBKDF2, cùng giá trị salt ngẫu nhiên và số vòng lặp lớn, để tạo khóa đủ dài và làm việc dò mật khẩu tốn nhiều thời gian.
- **Chế độ mã hóa:** AES cần một chế độ hoạt động. CBC dùng vector khởi tạo (IV) và phải đệm (padding) dữ liệu cho đủ khối. GCM dùng giá trị nonce và vừa mã hóa vừa xác thực: nếu sai khóa hoặc dữ liệu bị sửa, giải mã sẽ báo lỗi chứ không cho ra kết quả sai.
- **Lưu tham số cùng dữ liệu:** salt và nonce (hoặc IV) không cần giữ bí mật nhưng cần có khi giải mã, nên được ghép vào đầu gói dữ liệu mã hóa, thường kèm một dấu hiệu nhận biết.

![Hình 2.11: Hàm sinh khóa từ mật khẩu](../images/hinh-2-11.png)

*Hình 2.11: Hàm sinh khóa từ mật khẩu*

![Hình 2.12: Hàm mã hóa thông điệp](../images/hinh-2-12.png)

*Hình 2.12: Hàm mã hóa thông điệp*

Quá trình giải mã làm ngược lại: tách các tham số khỏi gói, tái tạo khóa từ mật khẩu và salt, rồi giải mã.

![Hình 2.13: Hàm giải mã thông điệp](../images/hinh-2-13.png)

*Hình 2.13: Hàm giải mã thông điệp*

## 2.3.4. Nhúng dữ liệu vào ảnh bằng phương pháp LSB

LSB (Least Significant Bit) là kỹ thuật thay bit có trọng số nhỏ nhất của giá trị điểm ảnh bằng bit của payload. Mỗi kênh màu là một số 8 bit từ 0 đến 255, và bit cuối cùng chỉ đóng góp 1 đơn vị vào giá trị. Vì vậy đổi bit này chỉ làm màu lệch tối đa 1 trên thang 255, mắt thường không nhận ra. Quy trình nhúng gồm các bước:

1.  Kiểm tra dung lượng: số bit của payload không được vượt quá số vị trí LSB có sẵn trong ảnh.

2.  Duyệt lần lượt các bit của payload và ghi vào LSB của các giá trị kênh màu liên tiếp (R, G, B của điểm ảnh thứ nhất, rồi điểm ảnh thứ hai, và cứ thế).

3.  Dựng ảnh mới từ dữ liệu đã sửa và lưu vào tệp riêng, giữ nguyên ảnh gốc.

Số bit LSB dùng trên mỗi kênh là một sự đánh đổi: dùng nhiều bit thì chứa được nhiều dữ liệu hơn nhưng ảnh biến dạng rõ hơn và dễ bị phát hiện hơn. Dùng 1 bit LSB là lựa chọn an toàn nhất về chất lượng ảnh.

![Hình 2.14: Hàm nhúng dữ liệu vào ảnh](../images/hinh-2-14.png)

*Hình 2.14: Hàm nhúng dữ liệu vào ảnh*

## 2.3.5. Giải mã payload từ ảnh Steganography

Giải mã là quá trình đảo ngược của nhúng. Bên nhận chỉ cần ảnh chứa tin và mật khẩu, không cần ảnh gốc. Các bước thực hiện:

1.  Mở ảnh chứa tin và lấy dữ liệu điểm ảnh.

2.  Đọc LSB của các vị trí đầu tiên, theo đúng thứ tự khi nhúng, để lấy tiêu đề độ dài.

3.  Kiểm tra độ dài hợp lệ: lớn hơn 0 và không vượt quá dung lượng ảnh. Nếu không, ảnh có thể chưa chứa tin.

4.  Đọc tiếp đúng số bit LSB mà độ dài chỉ ra.

5.  Ghép các bit lại thành chuỗi byte bằng hàm gom bit.

6.  Tách salt, nonce khỏi gói, tái tạo khóa từ mật khẩu và giải mã AES để có dữ liệu gốc.

7.  Xuất kết quả: hiển thị văn bản, hoặc ghi chuỗi byte ra tệp nếu payload là một tệp dữ liệu.

![Hình 2.15: Hàm trích xuất và giải mã dữ liệu từ ảnh](../images/hinh-2-15.png)

*Hình 2.15: Hàm trích xuất và giải mã dữ liệu từ ảnh*

Nếu mật khẩu sai hoặc ảnh bị chỉnh sửa, bước giải mã báo lỗi nhờ cơ chế xác thực của AES-GCM, nên người dùng không nhận được nội dung sai.

---

[← 2.2. Giấu tin bằng LSB](03-lsb-steganography.md) · [Mục lục](../README.md) · [2.4. Phát hiện ảnh có giấu tin →](05-phat-hien-giau-tin.md)
