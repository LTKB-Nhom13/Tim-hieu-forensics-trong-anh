# Tìm hiểu Forensics trong ảnh

Phần cơ sở lý thuyết của báo cáo môn Lập trình kịch bản (Nhóm 13, Học viện Kỹ thuật Mật mã): giám định ảnh số, giấu tin và phát hiện giấu tin trong ảnh.

## Mục lục

- **[Chương 1. Giới thiệu về Image Forensics](docs/01-image-forensics.md)**
  - [1.1. Tổng quan về đề tài](docs/01-image-forensics.md#11-tổng-quan-về-đề-tài)
  - [1.2. Giới thiệu về Image Forensics](docs/01-image-forensics.md#12-giới-thiệu-về-image-forensics)
  - [1.3. Mục tiêu của Image Forensics](docs/01-image-forensics.md#13-mục-tiêu-của-image-forensics)
  - [1.4. Các kỹ thuật cơ bản](docs/01-image-forensics.md#14-các-kỹ-thuật-cơ-bản)

- **[2.1. Kỹ thuật giấu tin trong ảnh](docs/02-giau-tin-trong-anh.md)**
  - [2.1.1. Khái niệm giấu tin trong ảnh](docs/02-giau-tin-trong-anh.md#211-khái-niệm-giấu-tin-trong-ảnh)
  - [2.1.2. Các tính chất của giấu tin trong ảnh](docs/02-giau-tin-trong-anh.md#212-các-tính-chất-của-giấu-tin-trong-ảnh)
  - [2.1.3. Các tiêu chí đánh giá kỹ thuật giấu tin](docs/02-giau-tin-trong-anh.md#213-các-tiêu-chí-đánh-giá-kỹ-thuật-giấu-tin)
  - [2.1.4. Định dạng ảnh và khả năng giấu tin](docs/02-giau-tin-trong-anh.md#214-định-dạng-ảnh-và-khả-năng-giấu-tin)
  - [2.1.5. Một số kỹ thuật giấu tin trong ảnh](docs/02-giau-tin-trong-anh.md#215-một-số-kỹ-thuật-giấu-tin-trong-ảnh)
  - [2.1.6. Một số ứng dụng của kỹ thuật giấu tin trong ảnh](docs/02-giau-tin-trong-anh.md#216-một-số-ứng-dụng-của-kỹ-thuật-giấu-tin-trong-ảnh)

- **[2.2. Giấu tin bằng LSB](docs/03-lsb-steganography.md)**
  - [2.2.1. Kỹ thuật giấu tin](docs/03-lsb-steganography.md#221-kỹ-thuật-giấu-tin)
  - [2.2.2. Mã hóa tin mật với khóa](docs/03-lsb-steganography.md#222-mã-hóa-tin-mật-với-khóa)
  - [2.2.3. Giải mã tin được giấu vào ảnh](docs/03-lsb-steganography.md#223-giải-mã-tin-được-giấu-vào-ảnh)
  - [2.2.4. Đánh giá kỹ thuật dựa trên tiêu chí](docs/03-lsb-steganography.md#224-đánh-giá-kỹ-thuật-dựa-trên-tiêu-chí)

- **[2.3. Cài đặt công cụ giấu tin](docs/04-cai-dat-giau-tin.md)**
  - [2.3.1. Xử lý ảnh với thư viện Pillow](docs/04-cai-dat-giau-tin.md#231-xử-lý-ảnh-với-thư-viện-pillow)
  - [2.3.2. Đọc và xử lý dữ liệu dạng bit](docs/04-cai-dat-giau-tin.md#232-đọc-và-xử-lý-dữ-liệu-dạng-bit)
  - [2.3.3. Mã hóa và bảo mật dữ liệu với AES](docs/04-cai-dat-giau-tin.md#233-mã-hóa-và-bảo-mật-dữ-liệu-với-aes)
  - [2.3.4. Nhúng dữ liệu vào ảnh bằng phương pháp LSB](docs/04-cai-dat-giau-tin.md#234-nhúng-dữ-liệu-vào-ảnh-bằng-phương-pháp-lsb)
  - [2.3.5. Giải mã payload từ ảnh Steganography](docs/04-cai-dat-giau-tin.md#235-giải-mã-payload-từ-ảnh-steganography)

- **[2.4. Phát hiện ảnh có giấu tin](docs/05-phat-hien-giau-tin.md)**
  - [2.4.1. Khái niệm](docs/05-phat-hien-giau-tin.md#241-khái-niệm)
  - [2.4.2. Phân loại các kịch bản phân tích giấu tin](docs/05-phat-hien-giau-tin.md#242-phân-loại-các-kịch-bản-phân-tích-giấu-tin)
  - [2.4.3. Phân loại các kỹ thuật phát hiện ảnh có giấu tin](docs/05-phat-hien-giau-tin.md#243-phân-loại-các-kỹ-thuật-phát-hiện-ảnh-có-giấu-tin)
  - [2.4.4. Phân tích trực quan bằng mặt phẳng bit LSB (LSB Plane Analysis)](docs/05-phat-hien-giau-tin.md#244-phân-tích-trực-quan-bằng-mặt-phẳng-bit-lsb-lsb-plane-analysis)
  - [2.4.5. Phân tích cấu trúc File (File Structure Analysis)](docs/05-phat-hien-giau-tin.md#245-phân-tích-cấu-trúc-file-file-structure-analysis)
  - [2.4.6. So sánh với file gốc](docs/05-phat-hien-giau-tin.md#246-so-sánh-với-file-gốc)
  - [2.4.7. Phân tích thống kê bằng kiểm định Chi-square](docs/05-phat-hien-giau-tin.md#247-phân-tích-thống-kê-bằng-kiểm-định-chi-square)

- **[2.5. Cài đặt công cụ phát hiện](docs/06-cai-dat-phat-hien.md)**
  - [2.5.1. Xử lý ảnh với thư viện OpenCV](docs/06-cai-dat-phat-hien.md#251-xử-lý-ảnh-với-thư-viện-opencv)
  - [2.5.2. Chuyển đổi không gian màu của ảnh](docs/06-cai-dat-phat-hien.md#252-chuyển-đổi-không-gian-màu-của-ảnh)
  - [2.5.3. Tính toán sự tương đồng dựa trên MSE và PSNR](docs/06-cai-dat-phat-hien.md#253-tính-toán-sự-tương-đồng-dựa-trên-mse-và-psnr)
  - [2.5.4. Kiểm tra Metadata ảnh bằng thư viện Pillow](docs/06-cai-dat-phat-hien.md#254-kiểm-tra-metadata-ảnh-bằng-thư-viện-pillow)
  - [2.5.5. Phân tích cấu trúc file sử dụng Binascii](docs/06-cai-dat-phat-hien.md#255-phân-tích-cấu-trúc-file-sử-dụng-binascii)
  - [2.5.6. Trích xuất giá trị Pixel cho phân tích LSB và Entropy](docs/06-cai-dat-phat-hien.md#256-trích-xuất-giá-trị-pixel-cho-phân-tích-lsb-và-entropy)
  - [2.5.7. Phân tích Entropy của bit LSB thông qua biểu đồ Matplotlib](docs/06-cai-dat-phat-hien.md#257-phân-tích-entropy-của-bit-lsb-thông-qua-biểu-đồ-matplotlib)
  - [2.5.8. Kiểm định thống kê Chi-square và tổ chức giao diện](docs/06-cai-dat-phat-hien.md#258-kiểm-định-thống-kê-chi-square-và-tổ-chức-giao-diện)

- **[Tài liệu tham khảo](docs/tai-lieu-tham-khao.md)**
