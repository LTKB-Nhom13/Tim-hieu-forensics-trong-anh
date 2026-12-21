# 2.2. Phương pháp giấu tin bằng bit ít quan trọng (LSB Steganography)

## 2.2.1. Kỹ thuật giấu tin

### a) Khái niệm

Kỹ thuật LSB (Least Significant Bits) là kỹ thuật giấu tin vào những bit có trọng số thấp, các bit ít quan trọng của một điểm ảnh, nhằm không gây ra sự chú ý khi sử dụng giác quan của con người (mắt và tai) để nhận diện sự khác biệt giữa trước và sau khi giấu tin (tránh để có thể nhận thấy sự thay đổi rõ rệt thông qua những giác quan của con người).

### b) Màu sắc trong ảnh số

Màu sắc trong ảnh số được biểu diễn bằng các giá trị số của các kênh màu cơ bản. Khi chuyển đổi ảnh thực sang ảnh số, người ta sử dụng các mô hình màu khác nhau để thể hiện dữ liệu hình ảnh. Dưới đây là một số hệ màu phổ biến:

#### Hệ màu RGB (Red - Green - Blue)

RGB là hệ màu phổ biến được sử dụng trong màn hình kỹ thuật số, ảnh số và các ứng dụng đồ họa. Mỗi điểm ảnh trong ảnh RGB được biểu diễn bởi ba thành phần màu cơ bản gồm đỏ (Red), xanh lá cây (Green) và xanh dương (Blue). Đối với ảnh RGB 24-bit, mỗi thành phần màu được biểu diễn bằng 8 bit, có giá trị từ 0 đến 255. Nhờ đó, hệ màu RGB có thể biểu diễn khoảng 16,7 triệu màu khác nhau

![Hình 2.4: hệ màu RGB](../images/hinh-2-04.png)

*Hình 2.4: hệ màu RGB*

**Ví dụ về màu trong hệ RGB:**

- (255, 0, 0) → Màu đỏ
- (0, 255, 0) → Màu xanh lá
- (0, 0, 255) → Màu xanh dương
- (255, 255, 255) → Màu trắng
- (0, 0, 0) → Màu đen

Khi sử dụng kỹ thuật LSB trong ảnh RGB, tin được giấu bằng cách thay đổi bit ít quan trọng nhất của mỗi kênh màu R, G, B.

#### Hệ màu LAB (CIE-LAB)

LAB là một hệ màu mô tả màu sắc theo cách gần với cách con người cảm nhận hơn so với RGB. Hệ LAB bao gồm ba thành phần:

- **L** (Lightness): Độ sáng (0 - 100).
- **A**: Thành phần màu từ xanh lá (-128) đến đỏ (+127).
- **B**: Thành phần màu từ xanh dương (-128) đến vàng (+127).

![Hình 2.5: Hệ màu LAB (CIE-LAB)](../images/hinh-2-05.png)

*Hình 2.5: Hệ màu LAB (CIE-LAB)*

So với RGB, LAB ít bị ảnh hưởng bởi ánh sáng và độ sáng môi trường, giúp nó phù hợp hơn trong một số kỹ thuật xử lý ảnh chuyên sâu. Tuy nhiên, do không phổ biến bằng RGB, LAB ít được sử dụng trong steganography.

Ảnh xám chỉ sử dụng một kênh duy nhất thay vì ba kênh như RGB. Mỗi pixel có giá trị từ 0 (đen) đến 255 (trắng), với các mức trung gian tạo thành các sắc thái xám.

- Khi áp dụng LSB trên ảnh xám 8-bit, mỗi pixel chỉ có một bit có thể được thay đổi để giấu tin.
- So với RGB, ảnh xám có khả năng giấu tin thấp hơn do không có nhiều kênh màu để sử dụng.

### c) Chuyển đổi dữ liệu và giấu tin

Các kỹ thuật giấu tin trong miền không gian được thực hiện bằng cách thay đổi trực tiếp giá trị màu hoặc cường độ sáng của các điểm ảnh được chọn. Một kỹ thuật giấu tin được sử dụng trong không gian ảnh là kỹ thuật chèn vào các bit ít quan trọng nhất của điểm ảnh. Phương pháp giấu tin LSB thực hiện bằng cách thay đổi các bit ít quan trọng của mỗi màu trong 24 bit màu hoặc chèn vào bit ít quan trọng của ảnh 8 bit.

![Hình 2.6: Ví dụ phương pháp LSB](../images/hinh-2-06.png)

*Hình 2.6: Ví dụ phương pháp LSB*

**Ví dụ:** chữ A có mã ASCII là 65, biểu diễn nhị phân 8 bit là `01000001`.

Với ảnh màu 24 bit, cần 3 điểm ảnh liên tiếp (9 kênh màu) để giấu 8 bit, kênh thứ 9 giữ nguyên:

```text
Trước:  10000000 10100100 10110101
        10110101 11110011 10110111
        11100111 10110011 00110011

Sau:    10000000 10100101 10110100
        10110100 11110010 10110110
        11100110 10110011 00110011
```

Các giá trị bị thay đổi là kênh thứ 2 đến thứ 7.

Với ảnh 8 bit, cần 8 điểm ảnh:

```text
Trước:  10000000 10100100 10110101 10110101 11110011 10110111 11100111 10110011
Sau:    10000000 10100101 10110100 10110100 11110010 10110110 11100110 10110011
```

Từ những ví dụ trên, ta có thể suy luận ra rằng phương pháp chèn vào các bit ít quan trọng thường có 50% cơ hội để thay đổi một bit ít quan trọng trong 8 bit, vì thế không tạo ra sự thay đổi lớn đối với ảnh gốc. Hay nói cách khác, ý tưởng cơ bản của kỹ thuật này là thay đổi các bit biểu diễn các giá trị mà khả năng tri giác của mắt người là kém nhất. Ví dụ như thay đổi giá trị các bit biểu diễn thành phần màu xanh hay biểu diễn thành phần độ chói của điểm ảnh, là những giá trị mà với một sự thay đổi nhỏ thì ta khó phát hiện ra sự thay đổi.

## 2.2.2. Mã hóa tin mật với khóa

Để tăng cường khả năng bảo mật, thông điệp có thể được mã hóa trước khi thực hiện giấu tin vào hình ảnh. Một số thuật toán mã hóa có thể được sử dụng như AES.

Sau khi mã hóa, nội dung thông điệp được chuyển thành dữ liệu nhị phân để phục vụ quá trình giấu tin. Khi cần khôi phục nội dung, người nhận phải có khóa phù hợp để giải mã thông điệp.

Cần phân biệt giữa mã hóa và giấu tin: mã hóa nhằm bảo vệ nội dung thông điệp, trong khi giấu tin nhằm che giấu sự tồn tại của thông điệp bên trong một đối tượng khác. Việc kết hợp hai phương pháp giúp tăng cường khả năng bảo vệ thông tin.

## 2.2.3. Giải mã tin được giấu vào ảnh

Quá trình giải mã được thực hiện ngược lại với quá trình giấu tin, bao gồm:

- Đọc dữ liệu điểm ảnh của hình ảnh chứa thông tin ẩn.
- Xác định các bit được sử dụng để lưu trữ thông tin.
- Thu thập và ghép các bit theo đúng thứ tự thành chuỗi nhị phân.
- Chuyển đổi chuỗi nhị phân thành dữ liệu tương ứng.
- Giải mã dữ liệu nếu thông điệp đã được mã hóa trước đó.

## 2.2.4. Đánh giá kỹ thuật dựa trên tiêu chí

**Bảng 2: Đánh giá kỹ thuật giấu tin**

| **Tiêu chí**                | **Đánh giá**                                                                                                                                                                       |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tính vô hình                | Cao, vì chỉ thay đổi bit thấp nhất. Nếu lượng tin giấu quá lớn, sự thay đổi rõ hơn và dễ bị phát hiện bằng phân tích thống kê.                                                     |
| Khả năng giấu tin           | Khá cao nhưng bị giới hạn bởi kích thước ảnh. Ảnh RGB 24 bit giấu được 3 bit/điểm ảnh, ảnh xám 8 bit chỉ 1 bit/điểm ảnh.                                                           |
| Chất lượng ảnh sau khi giấu | Gần như không đổi. Nếu giấu quá nhiều, biến đổi có thể bị lộ qua phân tích histogram hoặc phân bố điểm ảnh.                                                                        |
| Tính bền vững               | Thấp. Thông tin dễ mất khi ảnh bị nén mất dữ liệu (JPEG), biến đổi hình học hoặc các phép xử lý ảnh khác, vì các kỹ thuật này cũng khai thác cùng đặc điểm tri giác của mắt người. |

---

[← 2.1. Kỹ thuật giấu tin trong ảnh](02-giau-tin-trong-anh.md) · [Mục lục](../README.md) · [2.3. Cài đặt công cụ giấu tin →](04-cai-dat-giau-tin.md)
