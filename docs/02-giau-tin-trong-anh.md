# 2.1. Kỹ thuật giấu tin trong ảnh

## 2.1.1. Khái niệm giấu tin trong ảnh

Giấu tin trong ảnh là kỹ thuật nhúng dữ liệu vào một ảnh số sao cho ảnh gần như không thay đổi khi quan sát bằng mắt thường. Một hệ giấu tin gồm các thành phần:

- Ảnh gốc (cover image): ảnh được chọn để chứa tin.
- Thông điệp (payload): dữ liệu cần giấu, có thể là văn bản, ảnh hoặc tệp bất kỳ.
- Khóa (stego key): tham số bí mật điều khiển cách nhúng và tách tin (tùy chọn).
- Ảnh mang tin (stego image): ảnh sau khi đã nhúng thông điệp.

Giấu tin khác với mã hóa: mã hóa che giấu nội dung thông điệp, còn giấu tin che giấu sự tồn tại của thông điệp. Chẳng hạn, một tệp đã mã hóa trông như chuỗi ký tự lộn xộn nên người khác biết có bí mật, còn ảnh đã giấu tin thì vẫn giống ảnh thường. Hai kỹ thuật có thể kết hợp: mã hóa trước rồi mới giấu.

Kỹ thuật giấu tin được chia thành hai hướng chính:

- **Giấu tin mật (Steganography):** mục đích là truyền tin bí mật, nên cần khó bị phát hiện và giấu được nhiều tin. Ví dụ: giấu một tài liệu vào ảnh du lịch để gửi đi.
- **Thủy vân số (Watermarking):** mục đích là bảo vệ bản quyền hoặc xác thực ảnh, thường chỉ nhúng một lượng tin ngắn. Ví dụ: nhiếp ảnh gia nhúng tên mình vào ảnh, ảnh bị sao chép hay thu nhỏ thì vẫn tách ra được tên. Loại thủy vân dễ vỡ thì ngược lại, được thiết kế để hỏng khi ảnh bị chỉnh sửa.

**Bảng 1: So sánh giấu tin mật và thủy vân số**

| **Tiêu chí**    | **Giấu tin mật (Steganography)**                      | **Thủy vân số (Watermarking)**                                       |
|-----------------|-------------------------------------------------------|----------------------------------------------------------------------|
| Mục đích        | Truyền tin bí mật, che giấu sự tồn tại của tin        | Bảo vệ bản quyền, xác thực nguồn gốc, kiểm tra tính toàn vẹn của ảnh |
| Yêu cầu ưu tiên | Dung lượng lớn và khó bị phát hiện                    | Tính bền vững (hoặc khả năng phát hiện sửa đổi với thủy vân dễ vỡ)   |
| Dung lượng tin  | Lớn, có thể giấu cả tệp                               | Nhỏ, thường chỉ vài chục đến vài trăm bit (tên, mã, logo)            |
| Đối thủ         | Người phân tích tìm cách phát hiện sự tồn tại của tin | Người tìm cách xóa hoặc làm hỏng dấu thủy vân                        |
| Ảnh mang tin    | Ảnh gốc chỉ là vật chứa, có thể chọn tùy ý            | Chính là ảnh cần được bảo vệ                                         |

Về mô hình, mọi hệ giấu tin đều gồm hai quá trình trên. Ở phía gửi, bộ nhúng nhận ảnh gốc, thông điệp và khóa để tạo ra ảnh mang tin. Ảnh mang tin đi qua kênh truyền, nơi có thể bị nén, lọc, thêm nhiễu hoặc bị đối phương theo dõi. Ở phía nhận, bộ tách dùng khóa để khôi phục thông điệp. Tùy việc có cần ảnh gốc khi tách tin hay không, hệ thống được chia thành hai loại: tách tin mù (blind), chỉ cần ảnh mang tin và khóa, và tách tin không mù (non-blind), cần thêm ảnh gốc. Trong thực tế thường dùng loại mù vì người nhận hiếm khi có sẵn ảnh gốc.

![Hình 2.1: Mô hình tổng quát của hệ giấu tin trong ảnh](../images/hinh-2-01.png)

*Hình 2.1: Mô hình tổng quát của hệ giấu tin trong ảnh*

## 2.1.2. Các tính chất của giấu tin trong ảnh

- **Vật mang tin là dữ liệu tĩnh:** khác với âm thanh và video, ảnh không thay đổi theo thời gian, nên lượng tin giấu được bị giới hạn trong một khung hình.
- **Lợi dụng hạn chế của thị giác:** Giấu tin trong ảnh cũng gây ra những thay đổi trên dữ liệu ảnh gốc. Dữ liệu ảnh được quan sát bằng hệ thống thị giác con người, nên các kỹ thuật giấu tin phải đảm bảo yếu tố cơ bản là những thay đổi trên ảnh phải rất nhỏ, sao cho bằng mắt thường không thể nhìn ra được sự thay đổi đó, vì nếu như thế thì mới đảm bảo được an toàn cho thông tin giấu.
- **Phụ thuộc vào loại ảnh và định dạng:** Kỹ thuật giấu tin phụ thuộc vào các loại ảnh khác nhau, ảnh nhị phân, ảnh xám, ảnh màu, ảnh nén và không nén cần các kỹ thuật khác nhau. Ví dụ, ảnh đen trắng chỉ có hai giá trị, đổi một điểm từ trắng sang đen rất dễ bị thấy.
- **Đảm bảo chất lượng ảnh sau khi giấu tin:** Đây là yếu tố quan trọng đối với giấu tin trong ảnh. Sau khi giấu tin bên trong, ảnh phải đảm bảo yếu tố chỉ bị biến đổi ở mức không đáng kể, để có thể không bị phát hiện dễ dàng so với ảnh gốc.

## 2.1.3. Các tiêu chí đánh giá kỹ thuật giấu tin

### a) Tính vô hình

Như đã nêu, kỹ thuật giấu thông tin trong ảnh phụ thuộc rất nhiều vào hệ thống thị giác của con người. Tính vô hình thể hiện ở mức độ thay đổi của ảnh sau khi nhúng dữ liệu mà mắt người khó nhận biết. Khả năng này phụ thuộc vào đặc điểm màu sắc, độ sáng, kết cấu và mức độ nhạy cảm của hệ thống thị giác con người.

Để đo tính vô hình bằng số, người ta dùng MSE (sai số bình phương trung bình giữa ảnh gốc và ảnh mang tin) và PSNR (tỷ số tín hiệu cực đại trên nhiễu). Với ảnh 8 bit:

```math
\mathrm{PSNR} = 10\log_{10}\left(\frac{255^2}{\mathrm{MSE}}\right)\ \text{(dB)}
```

Trong đó MSE được tính bằng công thức:

```math
\mathrm{MSE} = \frac{1}{M \times N}\sum_{i=1}^{M}\sum_{j=1}^{N}\big(I(i,j)-K(i,j)\big)^2
```

với M × N là kích thước ảnh, I(i, j) và K(i, j) lần lượt là giá trị điểm ảnh tại vị trí (i, j) của ảnh gốc và ảnh mang tin.

**Ví dụ:** nếu MSE = 0,5 thì PSNR ≈ 51,14 dB. PSNR càng cao, ảnh mang tin càng giống ảnh gốc.

### b) Khả năng giấu thông tin

Khả năng giấu thông tin (Hiding Capacity) hay lượng thông tin giấu được (dung lượng) trong một ảnh được tính bằng tỉ lệ giữa lượng thông tin giấu và kích thước của ảnh. Các thuật toán giấu tin đều cố gắng đạt được mục tiêu giấu được nhiều tin và gây nhiễu không đáng kể. Thực tế, người ta luôn phải cân nhắc giữa dung lượng tin cần giấu với các tiêu chí khác như chất lượng (Quality), tính bền vững (Robustness) của thông tin giấu.

```math
C = \frac{\text{Số bit thông tin giấu}}{\text{Số pixel ảnh}}
```

Đơn vị thường dùng cho dung lượng C là bit trên điểm ảnh (bpp, bits per pixel).

Với ảnh RGB kích thước W × H, nếu mỗi kênh màu giấu 1 bit thì dung lượng tối đa là 3 × W × H bit. Ví dụ: ảnh 512 × 512 có thể chứa tối đa 3 × 512 × 512 = 786.432 bit, tương đương 98.304 byte (96 KB), ứng với C = 3 bpp.

### c) Chất lượng của ảnh có giấu tin

Chất lượng của ảnh có giấu tin được đánh giá qua sự cảm nhận của mắt người. Những ảnh có nhiều chi tiết, kết cấu phức tạp hoặc vùng biên thường có khả năng che giấu những thay đổi nhỏ tốt hơn so với các vùng màu đồng nhất. Tuy nhiên, việc lựa chọn ảnh còn phụ thuộc vào thuật toán giấu tin và yêu cầu về chất lượng ảnh.

### d) Tính bền vững của thông tin được giấu

Tính bền vững thể hiện qua việc các thông tin giấu không bị thay đổi khi ảnh mang tin phải chịu tác động của các phép xử lý ảnh như nén, lọc, biến đổi.

### e) Thuật toán và độ phức tạp tính toán

Cần nắm được một số kiến thức cơ bản về cấu trúc của ảnh để chọn ra thuật toán thích hợp cho việc giấu tin. Độ phức tạp của thuật toán giấu tin và tách tin là yếu tố quan trọng để đánh giá phương pháp giấu tin trong ảnh. Yêu cầu phức tạp tính toán phụ thuộc vào từng ứng dụng. Những ứng dụng theo hướng Watermark thường có thuật toán phức tạp hơn so với Steganography do phải đảm bảo vẫn tách được tin giấu sau các phép xử lý ảnh.

### f) Tính an toàn

Tính an toàn (Security) là khả năng chống lại việc bị phát hiện, hoặc bị tách và sửa tin trái phép, ngay cả khi đối phương biết rõ thuật toán nhúng. Vì vậy độ an toàn phải nằm ở khóa bí mật chứ không nằm ở việc giữ kín thuật toán. Về khả năng chống phát hiện, hệ giấu tin càng an toàn khi bộ phân tích càng khó phân biệt ảnh gốc với ảnh mang tin.

Các tiêu chí đánh giá kỹ thuật giấu tin có mối quan hệ chặt chẽ với nhau. Khi tăng lượng dữ liệu được nhúng vào ảnh, mức độ thay đổi của các pixel có thể tăng lên, làm giảm chất lượng ảnh và tăng nguy cơ bị phát hiện.

Ngược lại, nếu ưu tiên giữ nguyên chất lượng ảnh và tăng khả năng chống phát hiện, hệ thống có thể phải giảm dung lượng thông tin được giấu.

Do đó, một thuật toán giấu tin hiệu quả cần cân bằng giữa ba yếu tố chính:

- Tính vô hình (Imperceptibility): Hạn chế sự khác biệt giữa ảnh gốc và ảnh mang tin.
- Dung lượng (Capacity): Đảm bảo nhúng được lượng thông tin cần thiết.
- Tính bền vững (Robustness): Duy trì khả năng khôi phục thông tin khi ảnh chịu các tác động xử lý.

Ngoài ra, tính an toàn (Security) là yếu tố quan trọng nhằm hạn chế khả năng phát hiện sự tồn tại của thông tin ẩn.

![Hình 2.2: Ba yếu tố đánh đổi trong giấu tin](../images/hinh-2-02.png)

*Hình 2.2: Ba yếu tố đánh đổi trong giấu tin*

## 2.1.4. Định dạng ảnh và khả năng giấu tin

### a) Các định dạng ảnh phổ biến

Trong xử lý ảnh số, có nhiều định dạng ảnh được sử dụng, trong đó phổ biến nhất là JPEG, PNG, BMP, GIF, TIFF. Mỗi định dạng có đặc điểm riêng về cách lưu trữ dữ liệu, ảnh hưởng đến khả năng giấu tin.

- **BMP:** thường không nén, dễ giấu và tách tin, nhưng tệp lớn và ít được chia sẻ nên dễ gây chú ý.
- **PNG (Portable Network Graphics):** Khác với JPEG, PNG không làm mất thông tin hình ảnh trong quá trình lưu trữ. Định dạng này hỗ trợ bảng màu (palette-based), màu xám (grayscale), ảnh có độ trong suốt (alpha channel) và nhiều độ sâu màu khác nhau (8-bit, 16-bit). Đây là lựa chọn phù hợp cho steganography.
- **TIFF:** có thể nén hoặc không, chất lượng cao, tệp lớn, ít dùng để trao đổi.
- **GIF:** tối đa 256 màu nên khả năng giấu tin hạn chế, dễ gây sai màu khi sửa.
- **JPEG:** nén mất dữ liệu, tin giấu bằng LSB trên điểm ảnh sẽ bị mất khi lưu.

### b) Định dạng PNG và lý do được sử dụng cho giấu tin

PNG là một trong những định dạng phù hợp nhất để giấu tin trong ảnh bằng các kỹ thuật trong miền không gian như LSB do các ưu điểm sau:

- Bảo toàn dữ liệu hình ảnh: Vì PNG sử dụng nén không mất dữ liệu, nên mọi pixel trong ảnh được giữ nguyên. Điều này giúp tin ẩn giấu không bị biến dạng hoặc mất mát sau khi lưu ảnh.
- Hỗ trợ độ sâu màu cao: PNG có thể lưu trữ ảnh với 24-bit màu RGB hoặc 32-bit RGBA, tạo ra không gian lớn cho giấu tin mà không làm ảnh hưởng đáng kể đến chất lượng ảnh gốc.
- Không bị ảnh hưởng bởi nén mất dữ liệu: JPEG sử dụng thuật toán nén mất dữ liệu khiến thông tin bị biến đổi khi lưu ảnh, trong khi PNG giữ nguyên dữ liệu, giúp việc giấu và trích xuất tin dễ dàng hơn.
- Hỗ trợ kênh alpha (độ trong suốt): Một số kỹ thuật giấu tin có thể tận dụng kênh alpha trong ảnh PNG để ẩn dữ liệu mà không làm thay đổi kênh màu chính.

Tuy nhiên, PNG cũng có hạn chế cần lưu ý. Tệp PNG thường lớn hơn JPEG nên ảnh kích thước lớn có thể gây chú ý. Nhiều mạng xã hội và ứng dụng nhắn tin tự động nén lại ảnh khi tải lên (ví dụ chuyển sang JPEG), làm mất tin giấu trong điểm ảnh; một số công cụ tối ưu ảnh còn có thể loại bỏ dữ liệu ở kênh alpha. Vì vậy ảnh PNG mang tin nên được trao đổi dưới dạng tệp gốc, không qua bước nén lại.

## 2.1.5. Một số kỹ thuật giấu tin trong ảnh

### a) Giấu tin trong miền không gian

Kỹ thuật giấu tin trong miền không gian trực tiếp thay đổi giá trị của các pixel trong ảnh để nhúng dữ liệu. Đây là phương pháp phổ biến nhất vì dễ thực hiện và có hiệu suất tính toán thấp. Một số phương pháp tiêu biểu gồm:

#### Phương pháp LSB (giấu bit ít quan trọng)

Mỗi bit thông điệp thay cho bit cuối của một kênh màu, nên giá trị kênh đó thay đổi nhiều nhất là 1 đơn vị.

**Ví dụ:** giấu ba bit 0, 1, 0 vào một điểm ảnh RGB (bit cuối là bit bị thay):

```text
R: 11001011 (203) → 11001010 (202)
G: 10101100 (172) → 10101101 (173)
B: 10011001 (153) → 10011000 (152)
```

**Ưu điểm:** Dễ thực hiện, tốc độ nhanh, ảnh sau khi giấu tin không thay đổi nhiều.

**Nhược điểm:** Tin giấu dễ bị mất khi ảnh bị nén hoặc chỉnh sửa, đồng thời dễ bị phát hiện bằng phân tích thống kê.

Quá trình tách tin thực hiện ngược lại: đọc bit cuối của các kênh màu theo đúng thứ tự (và đúng vị trí nếu có khóa) rồi ghép các bit thành thông điệp. Để người nhận biết điểm dừng, thông điệp thường được đặt thêm phần đầu (header) chứa độ dài hoặc kết thúc bằng một dấu hiệu riêng.

Có hai cải tiến thường gặp để khắc phục nhược điểm của LSB. Thứ nhất, chọn vị trí điểm ảnh theo thứ tự giả ngẫu nhiên sinh từ khóa thay vì quét tuần tự, giúp phân tán tin trong ảnh và khó bị phát hiện hơn. Thứ hai, LSB matching (±1): khi bit cần giấu khác bit cuối hiện có thì cộng hoặc trừ 1 vào giá trị điểm ảnh thay vì ghi đè bit cuối, tránh được dấu vết cặp giá trị mà tấn công chi-bình phương khai thác.

#### Phương pháp PVD (Pixel Value Differencing)

Nguyên lý nhúng và trích xuất của phương pháp PVD

Trong phương pháp PVD, ảnh được chia thành các cặp pixel liền kề. Thuật toán tính độ chênh lệch giữa hai pixel để xác định số bit có thể nhúng.

Công thức tính độ chênh lệch:

```math
d = |P_1 - P_2|
```

Trong đó P₁ và P₂ là giá trị cường độ sáng của hai pixel.

Các cặp pixel có độ chênh lệch lớn thường nằm ở vùng có nhiều chi tiết nên có thể chứa nhiều bit hơn. Ngược lại, các cặp pixel có độ chênh lệch nhỏ thường nằm ở vùng phẳng nên chỉ có thể nhúng lượng dữ liệu thấp hơn để hạn chế biến dạng.

Khi trích xuất, hệ thống tiếp tục tính độ chênh lệch giữa hai pixel và dựa vào quy tắc phân vùng đã được thiết lập để xác định số bit thông tin đã nhúng.

Phương pháp PVD tận dụng đặc điểm kết cấu của ảnh để nâng cao dung lượng giấu tin, nhưng cần kiểm soát sự thay đổi pixel nhằm tránh tạo ra sai lệch hình ảnh dễ nhận biết.

**Ưu điểm:** Tận dụng được vùng nhiều chi tiết để giấu nhiều bit hơn, thay đổi tập trung ở vùng biên nên mắt thường khó nhận ra; với cùng lượng tin, ảnh thường ít bị biến dạng hơn so với LSB thay thế nhiều bit.

**Nhược điểm:** Thuật toán phức tạp hơn LSB, phải xử lý vấn đề tràn giá trị, và để lại dấu vết trong phân bố độ chênh nên vẫn có thể bị phát hiện bằng phân tích thống kê.

### b) Giấu tin trong miền tần số

Các kỹ thuật giấu tin trong miền tần số biến đổi dữ liệu ảnh sang miền tần số trước khi nhúng thông tin. Một số phương pháp phổ biến gồm:

#### Giấu tin bằng biến đổi DCT (Discrete Cosine Transform)

DCT là một kỹ thuật chuyển đổi dữ liệu từ miền không gian (giá trị điểm ảnh) sang miền tần số. DCT được sử dụng rộng rãi trong nén ảnh (JPEG), xử lý tín hiệu, và giấu tin trong ảnh. Thay vì nhúng trực tiếp vào pixel, dữ liệu được giấu vào các hệ số tần số của ảnh sau khi thực hiện phép biến đổi DCT.

Quy trình chung được minh họa ở Hình 2.3: ảnh được chia thành các khối 8×8 điểm ảnh, mỗi khối được biến đổi DCT rồi lượng tử hóa, thông điệp được nhúng vào các hệ số đã lượng tử hóa, cuối cùng dùng DCT ngược (IDCT) để tạo ảnh mang tin.

![Hình 2.3: Sơ đồ tổng quan về quá trình giấu tin sử dụng DCT](../images/hinh-2-03.png)

*Hình 2.3: Sơ đồ tổng quan về quá trình giấu tin sử dụng DCT*

**Ưu điểm:** Ảnh sau khi giấu tin vẫn có thể nén mà không làm mất dữ liệu ẩn (với điều kiện tin được giấu vào hệ số đã lượng tử hóa và ảnh được lưu lại với cùng bảng lượng tử; nếu nén lại với chất lượng khác, tin vẫn có thể bị mất).

**Nhược điểm:** Phức tạp hơn so với giấu tin trong miền không gian.

**Ví dụ:** một hệ số sau lượng tử hóa bằng 13 (nhị phân 1101). Muốn giấu bit 0, ta đổi bit cuối để được 12 (1100). Người nhận đọc bit cuối của hệ số này và được 0.

#### Giấu tin bằng biến đổi DWT (Discrete Wavelet Transform)

DWT phân tích ảnh thành các thành phần có tần số thấp và cao. Thông tin được giấu vào các hệ số tần số cao để giảm khả năng bị phát hiện.

Với ảnh hai chiều, một mức phân tích DWT (thường dùng wavelet Haar) tạo ra bốn dải con: LL (xấp xỉ, tần số thấp theo cả hai chiều, chứa phần lớn năng lượng ảnh) và ba dải chi tiết LH, HL, HH (chứa các chi tiết theo hướng ngang, dọc và chéo). Chọn dải để giấu là một sự đánh đổi: giấu vào LL bền vững hơn trước nén và lọc nhưng thay đổi dễ bị nhìn thấy, còn giấu vào các dải tần số cao khó nhận ra hơn nhưng dễ bị mất khi nén. Nhiều phương pháp chọn các dải trung gian (LH, HL) để dung hòa hai yêu cầu này.

**Ưu điểm:** Chống tấn công cao (khi chọn dải con phù hợp), giữ được chất lượng ảnh tốt.

**Nhược điểm:** Phức tạp hơn so với DCT, yêu cầu tính toán cao.

**Ví dụ:** cặp điểm ảnh (104, 100) được tách (bằng phép biến đổi Haar nguyên, trung bình làm tròn xuống) thành trung bình 102 và độ chênh 4. Quy ước độ chênh chẵn ứng với bit 0, độ chênh lẻ ứng với bit 1. Để giấu bit 1, ta đổi độ chênh thành 5, khi ghép lại được (105, 100).

### c) Giấu tin dựa trên mô hình thống kê

Phương pháp này không thay đổi trực tiếp giá trị pixel mà thay vào đó điều chỉnh các đặc trưng thống kê của ảnh để giấu dữ liệu.

**Ưu điểm:** Khả năng chống phát hiện cao hơn các phương pháp thay thế bit đơn giản như LSB.

**Nhược điểm:** Phức tạp, yêu cầu tính toán nhiều.

**Ví dụ:** Sử dụng histogram hoặc mô hình Markov để che giấu thông tin mà không làm thay đổi đáng kể hình ảnh.

### d) Giấu tin bằng kỹ thuật watermarking

Watermarking là một kỹ thuật giấu thông tin để bảo vệ bản quyền hoặc xác thực nguồn gốc ảnh. Khác với các phương pháp steganography thông thường, watermarking thường khó loại bỏ mà không làm ảnh hưởng đến ảnh gốc.

Thủy vân số có thể được phân loại dựa trên khả năng tồn tại của thông tin khi ảnh bị xử lý:

- Thủy vân bền vững (Robust Watermarking): Được thiết kế để tồn tại sau một số thao tác xử lý ảnh như nén, thay đổi kích thước hoặc lọc ảnh. Phương pháp này thường được sử dụng để bảo vệ bản quyền.
- Thủy vân bán bền vững (Semi-fragile Watermarking): Có khả năng chịu được một số thao tác xử lý thông thường nhưng có thể phát hiện những thay đổi vượt quá giới hạn cho phép.
- Thủy vân dễ vỡ (Fragile Watermarking): Được thiết kế để dễ bị phá vỡ khi ảnh bị chỉnh sửa, từ đó hỗ trợ phát hiện hành vi thay đổi hoặc giả mạo nội dung ảnh.

Việc lựa chọn loại thủy vân phụ thuộc vào mục đích sử dụng, chẳng hạn bảo vệ quyền sở hữu, xác thực nguồn gốc hoặc kiểm tra tính toàn vẹn của hình ảnh.

**Ưu điểm:** Bền vững với các phép xử lý ảnh, có thể dùng để xác thực ảnh.

**Nhược điểm:** Không thể chứa nhiều dữ liệu như các phương pháp khác.

### e) Steganalysis – Phân tích và phát hiện thông tin giấu tin

Steganalysis là quá trình phân tích nhằm xác định một hình ảnh có chứa thông tin được giấu hay không. Khác với quá trình trích xuất thông tin, Steganalysis tập trung vào việc phát hiện sự tồn tại của dữ liệu ẩn thông qua các đặc điểm bất thường trong hình ảnh.

Một số phương pháp phát hiện phổ biến:

- Phân tích trực quan (Visual Analysis): Quan sát các vùng ảnh có dấu hiệu bất thường về màu sắc, độ sáng hoặc cấu trúc pixel.
- Phân tích thống kê (Statistical Analysis): Kiểm tra sự thay đổi trong phân bố giá trị pixel, histogram và các đặc trưng thống kê của ảnh.
- Phân tích bằng học máy (Machine Learning): Sử dụng các mô hình học máy để phân loại ảnh bình thường và ảnh có chứa thông tin ẩn dựa trên các đặc trưng được trích xuất.
- Phân tích bằng học sâu (Deep Learning): Sử dụng mạng nơ-ron để nhận diện các dấu hiệu giấu tin phức tạp mà phương pháp thống kê truyền thống khó phát hiện.

Steganalysis đóng vai trò quan trọng trong việc đánh giá mức độ an toàn của thuật toán giấu tin. Một thuật toán có thể tạo ra ảnh gần như không khác biệt khi quan sát bằng mắt thường nhưng vẫn có thể bị phát hiện thông qua phân tích thống kê hoặc các mô hình học máy.

## 2.1.6. Một số ứng dụng của kỹ thuật giấu tin trong ảnh

Kỹ thuật giấu tin trong ảnh có nhiều ứng dụng quan trọng trong bảo mật, xác thực, điều tra pháp chứng và truyền thông an toàn. Dưới đây là một số ứng dụng tiêu biểu:

### a) Bảo vệ bản quyền số (Digital Watermarking)

Watermarking giúp nhúng dấu hiệu bản quyền vào ảnh để bảo vệ quyền sở hữu trí tuệ. Logo hoặc thông tin nhận diện có thể được nhúng mà không làm ảnh hưởng đáng kể đến chất lượng ảnh. Công nghệ này được sử dụng rộng rãi trong xuất bản kỹ thuật số, nhiếp ảnh chuyên nghiệp và chống sao chép trái phép trên Internet.

Thủy vân vô hình cũng đang được dùng để đánh dấu ảnh do trí tuệ nhân tạo tạo ra (ví dụ SynthID của Google DeepMind), thường kết hợp với siêu dữ liệu xác thực nguồn gốc theo chuẩn C2PA.

### b) Truyền thông bí mật (Covert Communication)

Kỹ thuật giấu tin hỗ trợ truyền tải thông tin một cách kín đáo thông qua ảnh số, giúp đảm bảo liên lạc an toàn mà không gây nghi ngờ. Ứng dụng điển hình bao gồm truyền tin trong quân sự, tình báo và bảo vệ quyền riêng tư cá nhân khi trao đổi thông tin nhạy cảm.

Mặt trái của ứng dụng này là việc bị lợi dụng để giấu mã độc hoặc làm rò rỉ dữ liệu. Ví dụ, bộ khai thác Stegano (do hãng ESET công bố năm 2016) giấu mã độc trong kênh alpha của ảnh PNG dùng làm quảng cáo. Vì vậy phát hiện thông tin giấu (steganalysis) cũng là một ứng dụng quan trọng trong an ninh mạng.

### c) Xác thực và chống giả mạo dữ liệu (Authentication & Tamper Detection)

Giấu tin có thể được sử dụng để nhúng dấu hiệu bí mật vào ảnh gốc nhằm xác thực tính toàn vẹn của ảnh. Khi ảnh bị chỉnh sửa hoặc giả mạo, dấu hiệu này sẽ thay đổi, giúp phát hiện hành vi gian lận. Công nghệ này thường được áp dụng trong giám sát, kiểm chứng hình ảnh báo chí và bảo vệ dữ liệu trong các hệ thống an ninh.

Công cụ chính cho ứng dụng này là thủy vân dễ vỡ hoặc bán bền vững: khi ảnh còn nguyên thì dấu hiệu tách ra đúng, khi ảnh bị sửa thì dấu hiệu sai đúng ở vùng bị sửa, nhờ đó có thể xác định vùng bị chỉnh sửa.

### d) Điều tra pháp chứng ảnh số (Image Forensics)

Trong lĩnh vực pháp chứng, giấu tin giúp xác định nguồn gốc ảnh, phát hiện chỉnh sửa hoặc nhúng thông tin nhận dạng vào hình ảnh phục vụ điều tra. Ứng dụng phổ biến bao gồm nhúng siêu dữ liệu vào ảnh để truy xuất nguồn gốc, phát hiện ảnh giả mạo trong điều tra tội phạm số và xác minh hình ảnh trong báo chí, truyền thông.

### e) Lưu trữ và truy xuất dữ liệu ẩn (Steganographic Data Storage)

Giấu tin cho phép nhúng thông tin quan trọng vào ảnh để lưu trữ an toàn như một lớp bảo vệ bổ sung bên cạnh mã hóa, không thay thế mã hóa. Ứng dụng này giúp bảo vệ dữ liệu cá nhân, lưu trữ thông tin quan trọng mà không thu hút sự chú ý, đảm bảo an toàn thông tin trong nhiều lĩnh vực.

Cần lưu ý giấu tin chỉ che giấu sự tồn tại của dữ liệu chứ không bảo vệ nội dung. Nếu tin bị phát hiện thì nội dung lộ nguyên vẹn, vì vậy dữ liệu nhạy cảm cần được mã hóa trước khi giấu.

Một ví dụ điển hình là ảnh y khoa (X-quang, cộng hưởng từ): thông tin bệnh nhân được giấu ngay trong ảnh để không bị tách rời khỏi ảnh, thường dùng giấu tin thuận nghịch để không làm sai lệch ảnh chẩn đoán.

---

[← Chương 1. Giới thiệu về Image Forensics](01-image-forensics.md) · [Mục lục](../README.md) · [2.2. Giấu tin bằng LSB →](03-lsb-steganography.md)
