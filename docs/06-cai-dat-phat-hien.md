# 2.5. Xây dựng đoạn mã phát hiện Steganography (Steganalysis)

## 2.5.1. Xử lý ảnh với thư viện OpenCV

OpenCV (Open Source Computer Vision Library) là thư viện mã nguồn mở hàng đầu dành cho thị giác máy tính và xử lý ảnh. Được phát triển ban đầu bởi Intel, OpenCV cung cấp bộ công cụ toán học và xử lý ảnh hiệu năng cao (tận dụng các thư viện tăng tốc phần cứng như IPP), hỗ trợ đa nền tảng và nhiều ngôn ngữ lập trình.

Trong chương trình phân tích, OpenCV đảm nhận các nhiệm vụ:

- Đọc ảnh màu dưới dạng ma trận điểm ảnh 3 kênh (BGR).
- Chuyển đổi giữa các không gian màu (Gray, HSV, Lab).
- Tính toán sai khác tuyệt đối giữa hai ma trận ảnh (cv2.absdiff).
- Tính lược đồ tần suất mức xám phục vụ tính Entropy (cv2.calcHist).

Do tên tệp ảnh trong thực tế thường chứa ký tự tiếng Việt có dấu, hàm cv2.imread mặc định có thể trả về giá trị None trên Windows. Chương trình khắc phục bằng cách đọc luồng byte thô bằng np.fromfile rồi giải mã bộ nhớ qua cv2.imdecode:

![Hình 2.17: Đọc ảnh bằng OpenCV, xử lý an toàn với tên tệp tiếng Việt](../images/hinh-2-17.png)

*Hình 2.17: Đọc ảnh bằng OpenCV, xử lý an toàn với tên tệp tiếng Việt*

Bên cạnh đó, do OpenCV lưu trữ kênh màu theo thứ tự **BGR** (Blue – Green – Red) thay vì RGB, chương trình định nghĩa bảng ánh xạ chỉ số kênh màu nhằm đảm bảo truy xuất chính xác khi phân tích LSB:

![Hình 2.18: Khai báo hằng số kênh màu](../images/hinh-2-18.png)

*Hình 2.18: Khai báo hằng số kênh màu*

## 2.5.2. Chuyển đổi không gian màu của ảnh

Lựa chọn không gian màu để đối chiếu ảnh là yếu tố quan trọng, ảnh hưởng trực tiếp đến khả năng phát hiện thay đổi điểm ảnh. Mỗi không gian màu làm nổi bật một khía cạnh khác nhau của thông tin hình ảnh: RGB phản ánh trực tiếp cường độ ba kênh màu; Grayscale tập trung vào độ chói; HSV tách biệt sắc thái (Hue), độ bão hòa (Saturation) và giá trị sáng (Value); trong khi Lab biểu diễn màu theo cảm nhận thị giác đồng đều của con người.

Hàm so_sanh_anh() sử dụng bảng ánh xạ mã chuyển đổi của OpenCV để đồng thời tạo lập 4 phiên bản ảnh cho cả ảnh gốc và ảnh nghi vấn:

![Hình 2.19: Chuyển đổi ảnh sang các không gian màu Gray, HSV, Lab bằng OpenCV](../images/hinh-2-19.png)

*Hình 2.19: Chuyển đổi ảnh sang các không gian màu Gray, HSV, Lab bằng OpenCV*

Việc tính sai khác trên nhiều không gian màu giúp tăng độ nhạy phát hiện: có những can thiệp LSB rất khó thấy trên RGB nhưng lại bộc lộ rõ trên kênh Value của HSV hoặc kênh L của Lab. Ngoài phần tính toán số liệu, chương trình còn dùng Matplotlib để hiển thị trực quan 6 ảnh chuyển đổi (Gray, HSV, Lab cho cả gốc và nghi vấn) kèm bản đồ nhị phân đánh dấu các pixel bị thay đổi.

## 2.5.3. Tính toán sự tương đồng dựa trên MSE và PSNR

Mắt người có giới hạn phân biệt các khác biệt nhỏ về màu sắc và độ sáng. Vì vậy, để lượng hóa mức độ sai lệch giữa ảnh gốc và ảnh nghi vấn, chương trình sử dụng hai độ đo toán học: **Mean Squared Error (MSE)** và **Peak Signal-to-Noise Ratio (PSNR)**.

MSE là trung bình bình phương sai số giữa các giá trị điểm ảnh tương ứng của hai ảnh. Với ảnh 8 bit, MSE nhận giá trị từ 0 (hai ảnh giống hệt nhau) đến $255^2 = 65025$ (trên lý thuyết).

Công thức MSE:

```math
\mathrm{MSE} = \frac{1}{N}\sum_{i=1}^{N}\big(I_1(i)-I_2(i)\big)^2
```

và PSNR:

```math
\mathrm{PSNR} = 10\log_{10}\left(\frac{255^2}{\mathrm{MSE}}\right)\ \text{(dB)}
```

![Hình 2.20: Tính toán sự khác biệt giữa 2 ảnh sử dụng MSE và PSNR](../images/hinh-2-20.png)

*Hình 2.20: Tính toán sự khác biệt giữa 2 ảnh sử dụng MSE và PSNR*

Trước khi trừ hai ma trận ảnh, chương trình ép kiểu dữ liệu sang np.float64 nhằm tránh tràn số khi tính toán với kiểu số nguyên không dấu uint8. Trường hợp đặc biệt MSE = 0 (hai ảnh trùng khít), hàm trả về giá trị vô cùng (inf) thay vì gây lỗi chia cho 0.

Ngoài ra, chương trình xác định số pixel bị thay đổi bằng phép sai khác tuyệt đối trên cả 3 kênh màu:

![Hình 2.21: Đếm số lượng pixel có ít nhất một kênh màu bị thay đổi](../images/hinh-2-21.png)

*Hình 2.21: Đếm số lượng pixel có ít nhất một kênh màu bị thay đổi*

Theo lý thuyết LSB, khi chỉ nhúng 1 bit cuối trên 1 kênh màu, chênh lệch giá trị điểm ảnh tối đa là 1 đơn vị, do đó MSE thường rất nhỏ (< 1) và PSNR rất cao (trên 50 dB). Nếu MSE lớn bất thường, đó là dấu hiệu ảnh đã bị can thiệp sâu hoặc bị nén mất dữ liệu.

## 2.5.4. Kiểm tra Metadata ảnh bằng thư viện Pillow

Metadata là tập hợp thông tin mô tả ảnh (kích thước, chế độ màu, thông số máy ảnh, Exif, các khối văn bản chú thích...) được lưu kèm trong tệp. Kẻ tấn công thường lợi dụng các trường như ImageDescription, Artist, UserComment hoặc các khối tEXt/iTXt của PNG để giấu thông điệp mà không làm thay đổi điểm ảnh.

Chương trình sử dụng thư viện Pillow (PIL) với hàm Image.open() và img.getexif() để trích xuất toàn bộ thẻ Exif chuẩn, đồng thời duyệt qua từ điển img.info để liệt kê các thông tin bổ sung (comment, phần mềm tạo ảnh, thời gian chỉnh sửa...). Kết quả được ánh xạ tên thẻ từ ExifTags.TAGS sang tên dễ đọc.

![Hình 2.22: Kiểm tra Metadata ảnh bằng thư viện Pillow](../images/hinh-2-22.png)

*Hình 2.22: Kiểm tra Metadata ảnh bằng thư viện Pillow*

Việc giới hạn hiển thị repr(v)\[:100\] giúp tránh treo giao diện nếu trường metadata chứa dữ liệu nhị phân lớn (như ảnh thu nhỏ EXIF thumbnail).

## 2.5.5. Phân tích cấu trúc file sử dụng Binascii

Thư viện binascii trong Python cung cấp các hàm chuyển đổi qua lại giữa dữ liệu nhị phân và biểu diễn hexadecimal/ASCII. Trong chương trình, hàm kiem_tra_cau_truc() đọc toàn bộ tệp ảnh dưới dạng chuỗi byte và dùng binascii.hexlify() để giải mã 16 byte đầu tiên, từ đó nhận dạng magic number – dãy byte đặc trưng nhận diện định dạng tệp.

Bên cạnh việc kiểm tra magic number, chương trình còn đối chiếu phần mở rộng tệp với định dạng thực tế (ví dụ: magic number của PNG là 89504e470d0a1a0a nhưng đuôi tệp lại là .jpg – dấu hiệu giả mạo định dạng), đồng thời cài đặt hàm tim_ket_thuc() để dò quét cấu trúc khối và tìm dấu kết thúc ảnh:

- Với PNG: duyệt tuần tự các khối (chunk) dựa trên trường độ dài 4 byte big-endian, dừng khi gặp khối IEND.
- Với JPEG: duyệt các marker cho đến khi gặp 0xDA (Start of Scan), sau đó tìm cặp byte kết thúc FF D9 (EOI).

![Hình 2.23: Xác định vị trí kết thúc ảnh theo magic number](../images/hinh-2-23.png)

*Hình 2.23: Xác định vị trí kết thúc ảnh theo magic number*

![Hình 2.24: Kiểm tra cấu trúc tệp và cảnh báo dữ liệu nối thêm (EOF)](../images/hinh-2-24.png)

*Hình 2.24: Kiểm tra cấu trúc tệp và cảnh báo dữ liệu nối thêm (EOF)*

Nếu phát hiện số byte thực tế lớn hơn vị trí kết thúc ảnh (len(data) \> ket_thuc), chương trình cảnh báo có dữ liệu ẩn nối thêm vào vùng EOF và trích xuất thử nội dung phần dư để hiển thị.

## 2.5.6. Trích xuất giá trị Pixel cho phân tích LSB và Entropy

Ảnh số được cấu tạo từ các phần tử ảnh gọi là pixel. Để phát hiện dấu hiệu giấu tin bằng LSB, chương trình thực hiện quy trình trích xuất bit ít quan trọng nhất của từng điểm ảnh trên kênh màu được người dùng lựa chọn (Blue, Green hoặc Red).

Điểm khác biệt của công cụ so với cách làm thủ công là việc chia nhỏ chuỗi bit LSB thành các khối có kích thước cố định BS = 100 pixel (thong_ke_khoi()). Với mỗi khối, chương trình tính:

- Trung bình LSB ($p$): tỷ lệ bit 1 trong khối.
- Entropy nhị phân của khối: $H = -p\log_2 p - (1-p)\log_2(1-p)$

![Hình 2.25: Tính giá trị trung bình của LSB trong mỗi khối](../images/hinh-2-25.png)

*Hình 2.25: Tính giá trị trung bình của LSB trong mỗi khối*

Việc dùng np.clip(p, 1e-12, 1 - 1e-12) nhằm tránh lỗi log2(0) khi một khối toàn bit 0 hoặc toàn bit 1. Ngoài ra, hàm calculate_entropy() tính Entropy Shannon trên toàn bộ ảnh xám bằng lược đồ tần suất cv2.calcHist. Theo nguyên lý tại Mục 2.4.4, nếu ảnh bị nhúng LSB tuần tự hoặc nhúng dữ liệu mã hóa, các khối LSB sẽ có xu hướng tiến gần trạng thái ngẫu nhiên: trung bình tiến về 0.5, entropy tiến về 1 bit và độ lệch chuẩn giữa các khối giảm mạnh.

## 2.5.7. Phân tích Entropy của bit LSB thông qua biểu đồ Matplotlib

Để trực quan hóa kết quả phân tích, chương trình sử dụng thư viện Matplotlib để vẽ biểu đồ phân tán theo từng khối. Cửa sổ biểu đồ gồm lưới 2×2:

- Hàng trên: ảnh gốc (Original Image) – gồm biểu đồ trung bình LSB và biểu đồ Entropy.
- Hàng dưới: ảnh giấu tin (Modified Image) – gồm biểu đồ trung bình LSB và biểu đồ Entropy.
- Trục tung giới hạn [0; 1] cho trung bình LSB và [0; 1,05] cho Entropy; trục hoành là chỉ số khối (Block number).

![Hình 2.26: Vẽ biểu đồ phân tích LSB sử dụng Matplotlib](../images/hinh-2-26.png)

*Hình 2.26: Vẽ biểu đồ phân tích LSB sử dụng Matplotlib*

Bên cạnh đó, chương trình cài đặt thêm hàm mat_phang_lsb() trích xuất trực tiếp bit cuối của từng kênh màu ((img\[:,:,idx\] & 1) \* 255) và hiển thị dưới dạng ảnh đen – trắng, tương ứng với kỹ thuật LSB Plane Analysis.

![Hình 2.27: Trích xuất mặt phẳng bit LSB của từng kênh màu](../images/hinh-2-27.png)

*Hình 2.27: Trích xuất mặt phẳng bit LSB của từng kênh màu*

## 2.5.8. Kiểm định thống kê Chi-square và tổ chức giao diện

Kiểm định Chi-square được cài đặt nhằm phát hiện dấu vết nhúng LSB ngay cả khi chỉ có ảnh nghi vấn (kịch bản Stego-only attack). Ý tưởng: khi LSB bị thay thế ngẫu nhiên, tần suất của các cặp giá trị chẵn/lẻ liền kề $(2i, 2i+1)$ sẽ xấp xỉ bằng nhau. Chương trình gồm 2 hàm:

- Hàm chi_square_lsb(values): nhận mảng giá trị điểm ảnh của một kênh màu, đếm tần suất bằng np.bincount, tính trung bình cặp yᵢ = (h₂ᵢ + h₂ᵢ₊₁)/2, rồi tính thống kê χ² và p-value thông qua phân phối Chi-square của scipy.stats.

![Hình 2.28: Tính kiểm định Chi-square trên một kênh màu](../images/hinh-2-28.png)

*Hình 2.28: Tính kiểm định Chi-square trên một kênh màu*

- Hàm kiem_dinh_chi_square(): là hàm xử lý giao diện, cho phép chọn một hoặc nhiều ảnh cùng lúc thông qua askopenfilenames (tiện so sánh ảnh gốc và ảnh nghi vấn). Với mỗi ảnh, hàm lặp qua 3 kênh màu trong từ điển KENH (Blue, Green, Red) và in ra giá trị chi2, p-value tương ứng.

![Hình 2.29: Kiểm định Chi-square cho nhiều ảnh và cả 3 kênh màu](../images/hinh-2-29.png)

*Hình 2.29: Kiểm định Chi-square cho nhiều ảnh và cả 3 kênh màu*

Điều kiện m = y \> 0 loại bỏ các cặp giá trị có tần suất bằng 0 để tránh lỗi chia cho 0 khi tính χ². Hàm chi2.sf(stat, m.sum() - 1) tính p-value (survival function) với bậc tự do bằng số cặp hợp lệ trừ 1. Giá trị p-value gần 1 cho thấy phân bố bit 0/1 gần như cân bằng — dấu hiệu nghi vấn ảnh đã bị nhúng LSB; ngược lại p-value gần 0 là chưa thấy dấu hiệu bất thường.

---

[← 2.4. Phát hiện ảnh có giấu tin](05-phat-hien-giau-tin.md) · [Mục lục](../README.md) · [Tài liệu tham khảo →](tai-lieu-tham-khao.md)
