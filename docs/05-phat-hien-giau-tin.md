# 2.4. Phát hiện ảnh có giấu tin

## 2.4.1. Khái niệm

Phát hiện ảnh giấu tin (image steganalysis) là kỹ thuật phát hiện sự tồn tại của thông tin được giấu trong một ảnh. Giống như thám mã đối với mật mã, mục đích của steganalysis là phát hiện thông tin ẩn và làm mất tính bí mật của ảnh mang tin.

Về bản chất, đây là bài toán phân loại nhị phân: xếp một ảnh bất kỳ vào một trong hai lớp là ảnh gốc hoặc ảnh có giấu tin (ảnh stego). Hiệu quả và độ tin cậy của kỹ thuật phát hiện thường được đánh giá bằng ba độ đo: độ chính xác P (precision), độ bao phủ R (recall) và độ trung bình điều hòa F (F-measure).

## 2.4.2. Phân loại các kịch bản phân tích giấu tin

- **Tấn công chỉ có tệp stego (Stego-only attack).** Nhà phân tích chỉ thu thập được duy nhất tệp ảnh chứa tin nghi ngờ. Đây là kịch bản phổ biến nhất và thách thức nhất trong thực tế điều tra kỹ thuật số khi không có ảnh gốc, không biết thông điệp bí mật và không có công cụ giấu tin.
- **Tấn công đã biết ảnh gốc (Known cover attack).** Nhà phân tích thu thập được cả ảnh gốc và ảnh chứa tin. Kịch bản này cho phép so sánh trực tiếp các sai lệch về giá trị điểm ảnh, dung lượng tệp, sự thay đổi số lượng màu duy nhất hoặc phát hiện các vùng đệm và cắt ảnh do thuật toán giấu tin tạo ra.
- **Tấn công đã biết thông điệp (Known message attack).** Nhà phân tích đã nắm giữ thông điệp bí mật và có tệp ảnh chứa tin. Quá trình phân tích tập trung vào sự tương quan giữa cấu trúc thông điệp đã biết với các biến đổi trong tệp chứa tin nhằm xác định vị trí nhúng hoặc cơ chế mã hóa và nhúng dữ liệu.
- **Tấn công chọn tệp stego hoặc đã biết công cụ (Chosen stego attack).** Nhà phân tích sở hữu cả tệp chứa tin và công cụ hoặc thuật toán giấu tin. Kịch bản này giúp điều tra viên trích xuất cấu trúc chữ ký, cơ chế chèn bit hoặc mô phỏng lại quá trình nhúng để kiểm chứng và giải mã thông điệp bí mật.

## 2.4.3. Phân loại các kỹ thuật phát hiện ảnh có giấu tin

Có nhiều cách để phân tích một ảnh nghi ngờ có chứa tin ẩn. Các kỹ thuật phát hiện thường được phân loại theo hai tiêu chí: cách tiếp cận và mục tiêu phân tích.

### a) Phân loại theo cách tiếp cận

- **Kiểm tra trực quan (Visual Inspection):** người phân tích quan sát ảnh bằng mắt để tìm nhiễu hoặc những chỗ bất thường mà thuật toán tự động có thể bỏ sót.
- **Phân tích thống kê (Statistical Analysis):** xem xét các đặc tính thống kê của ảnh như biểu đồ tần suất (histogram), mức tương quan giữa các điểm ảnh lân cận, các mô men bậc cao, rồi đối chiếu với đặc tính của ảnh tự nhiên để tìm sai lệch.
- **Học máy (Machine Learning):** huấn luyện bộ phân loại trên tập ảnh gốc (cover) và ảnh chứa tin để máy tự học các mẫu phân biệt hai loại ảnh.
- **Phân tích dựa trên đặc trưng (Feature-based Analysis):** trích các đặc trưng như cấu trúc, màu sắc, biên cạnh, hệ số wavelet từ ảnh, rồi so với giá trị thường gặp ở ảnh sạch. Nhóm này thường được dùng kết hợp với học máy.
- **Phân tích đặc thù theo thuật toán (Model-specific Analysis):** nhắm vào điểm yếu đã biết của một thuật toán giấu tin cụ thể (ví dụ LSB), nên đòi hỏi biết trước thuật toán đó.

### b) Phân loại theo mục tiêu phân tích

- **Phân tích mù (Blind Steganalysis):** phát hiện dữ liệu ẩn mà không cần biết trước thuật toán giấu tin hay loại ảnh dùng làm vật mang.
- **Phân tích định vị (Localization Steganalysis):** xác định vùng nghi ngờ có chứa dữ liệu ẩn trong ảnh.
- **Phân tích định lượng (Quantitative Steganalysis):** ước lượng lượng dữ liệu bí mật (tải trọng, payload) đã được giấu.
- **Phân tích pháp y (Forensic Steganalysis):** phục vụ điều tra pháp lý, hình sự thông qua việc phát hiện kỹ thuật giấu tin, phục hồi dữ liệu và các phân tích hỗ trợ như phân tích mức lỗi (Error Level Analysis).

## 2.4.4. Phân tích trực quan bằng mặt phẳng bit LSB (LSB Plane Analysis)

### a) Khái niệm

Phân tích trực quan là hình thức phát hiện ảnh giấu tin đơn giản nhất: người phân tích dùng mắt thường để kiểm tra ảnh nghi ngờ, tìm các điểm bất thường dễ nhận thấy. Dạng phổ biến nhất nhắm vào giấu tin LSB là phân tích mặt phẳng bit LSB (LSB Plane Analysis), do hai nhà khoa học máy tính người Đức là Andreas Westfeld và Andreas Pfitzmann đề xuất. Phương pháp tách các bit ít quan trọng nhất (LSB) của từng điểm ảnh để tạo thành một mặt phẳng nhị phân (Bit Plane), rồi biểu diễn dưới dạng ảnh đen – trắng để quan sát. Phương pháp chỉ cần ảnh nghi ngờ, không cần ảnh gốc.

Mục đích chính là phát hiện sự phân bố bất thường của các bit 0 và 1, tức những cấu trúc hoặc dấu hiệu có thể liên quan đến dữ liệu đã giấu. Tuy nhiên, kỹ thuật này không trực tiếp giải mã nội dung được giấu mà chủ yếu giúp nhận biết ảnh có những đặc điểm đáng nghi ngờ so với ảnh thông thường.

### b) Nguyên lý phát hiện

Ảnh được phân tích bằng cách trích xuất các bit ít quan trọng nhất (LSB) của từng điểm ảnh để tạo thành mặt phẳng bit LSB. Sau đó, tiến hành quan sát và phân tích sự phân bố của các bit 0 và 1 trên mặt phẳng này.

Khi dữ liệu được giấu bằng kỹ thuật thay thế LSB, các bit LSB của những điểm ảnh được sử dụng sẽ bị thay đổi theo nội dung thông điệp. Nếu dữ liệu nhúng có đặc điểm phân bố khác với các bit LSB ban đầu, sự phân bố và cấu trúc của mặt phẳng LSB có thể xuất hiện những thay đổi bất thường. Những dấu hiệu này được sử dụng làm cơ sở để nhận biết khả năng ảnh có chứa dữ liệu được giấu.

Đối với dữ liệu văn bản ASCII, tùy thuộc vào nội dung thông điệp, tỷ lệ xuất hiện của bit 0 và bit 1 có thể không cân bằng. Tuy nhiên, sự mất cân bằng này không phải dấu hiệu mang tính quyết định. Vì vậy, cần kết hợp quan sát trực quan với phân tích thống kê để nâng cao độ tin cậy khi phát hiện.

![Hình 2.16: Ảnh không giấu tin (trái) và ảnh giấu tin (phải), vùng chứa thông điệp hiện ra dưới dạng nhiễu ở nửa trên ảnh](../images/hinh-2-16.png)

*Hình 2.16: Ảnh không giấu tin (trái) và ảnh giấu tin (phải), vùng chứa thông điệp hiện ra dưới dạng nhiễu ở nửa trên ảnh*

Phân tích mặt phẳng bit LSB đơn giản, trực quan, không cần ảnh gốc và hiệu quả với các thuật toán giấu kém như nhúng tuần tự. Tuy nhiên, phương pháp khó phát hiện nhúng ngẫu nhiên, ảnh nhiều nhiễu hoặc dữ liệu đã mã hóa, không áp dụng được cho JPEG và mang tính chủ quan nên cần kết hợp phân tích thống kê để tăng độ tin cậy.

## 2.4.5. Phân tích cấu trúc File (File Structure Analysis)

### a) Khái niệm

Kiểm tra cấu trúc File là phương pháp phân tích các thành phần và cách tổ chức dữ liệu bên trong tệp ảnh dựa trên cấu trúc tiêu chuẩn của định dạng tương ứng. Thông qua việc đối chiếu cấu trúc thực tế với cấu trúc hợp lệ của định dạng ảnh, người phân tích có thể phát hiện những bất thường như dữ liệu được chèn vào các vùng không thông thường, dữ liệu nối thêm sau dấu kết thúc ảnh hoặc các thành phần có kích thước và nội dung không phù hợp. Những dấu hiệu này có thể cho thấy tệp ảnh đã bị chỉnh sửa nhằm che giấu thông tin, từ đó hỗ trợ quá trình phát hiện dữ liệu ẩn.

### b) Cơ sở lý thuyết

Mỗi định dạng ảnh có cấu trúc lưu trữ riêng, trong đó có thể khái quát thành ba thành phần chính:

- Phần đầu (Header): Chứa thông tin nhận dạng tệp và các thông số cần thiết để phần mềm xác định định dạng, đọc và xử lý dữ liệu.
- Phần dữ liệu (Data): Chứa nội dung chính của tệp ảnh, bao gồm dữ liệu hình ảnh và các thông tin liên quan.
- Dấu hiệu kết thúc: Đánh dấu vị trí kết thúc của dữ liệu ảnh. Ví dụ, JPEG sử dụng dấu EOI (FF D9), trong khi PNG sử dụng khối IEND.

Một số cách giấu tin không làm thay đổi nội dung hình ảnh mà chỉ nối thêm dữ liệu vào sau dấu hiệu kết thúc tệp. Vì vậy, ảnh vẫn hiển thị bình thường nhưng bên trong tệp có thể chứa thêm thông tin ẩn.

Nếu dữ liệu được nối thêm chưa mã hóa, người phân tích có thể sử dụng Hex Editor để tìm và đọc nội dung đó. Đây là cơ sở để phát hiện dữ liệu giấu tin thông qua việc kiểm tra cấu trúc tệp ảnh.

### c) Các kỹ thuật chính

#### 1. Phân tích vùng EOF và Exif header

Phân tích vùng EOF và Exif header là kỹ thuật kiểm tra cấu trúc tệp ảnh nhằm phát hiện dữ liệu được chèn vào những vị trí không thuộc nội dung hình ảnh. Hai cách giấu tin đơn giản thường gặp là nối thêm thông điệp vào sau dấu hiệu kết thúc ảnh, hoặc nhúng thông điệp vào các trường metadata. Một số công cụ giấu tin chèn dữ liệu sau marker EOI, số khác dùng các marker Exif hoặc Comment của JPEG để chứa tin. Phương pháp này tập trung vào hai khu vực:

- Vùng EOF (End of File): là phần dữ liệu nằm sau dấu kết thúc ảnh (EOI, FF D9 với JPEG; khối IEND với PNG) cho đến hết tệp. Thông thường vùng này không chứa dữ liệu.
- Vùng Exif Header và metadata: là các đoạn dữ liệu lưu siêu thông tin của ảnh như Exif, Comment, đặc biệt là các trường có khả năng chứa nội dung bổ sung.

Nguyên lý hoạt động của phương pháp dựa trên việc kiểm tra các vị trí trong tệp ảnh có thể bị lợi dụng để chèn dữ liệu bổ sung, cụ thể:

- Phân tích vùng EOF: Xác định dấu kết thúc ảnh JPEG (FF D9), sau đó kiểm tra dữ liệu xuất hiện phía sau dấu này. Nếu có dữ liệu bổ sung, tiến hành trích xuất và kiểm tra nội dung để xác định dấu hiệu giấu tin.
- Phân tích Exif Header: Kiểm tra các trường metadata của ảnh như ImageDescription, Artist, UserComment. Nếu phát hiện nội dung bất thường hoặc không liên quan đến thông tin ảnh, cần kiểm tra thêm khả năng dữ liệu được giấu trong các trường này.

Dữ liệu được chèn thêm nếu không được mã hóa có thể được đọc trực tiếp dưới dạng văn bản. Người phân tích có thể sử dụng các trình chỉnh sửa mã Hex (Hex Editor) để quan sát dữ liệu ở dạng hexadecimal và ASCII, từ đó xác định vị trí và nội dung đáng nghi.

#### 2. Nhận dạng chữ ký phần mềm

Một số phần mềm giấu tin tạo ra các dấu hiệu đặc trưng trong tệp ảnh sau khi nhúng thông điệp. Những dấu hiệu này được gọi là chữ ký phần mềm, giúp người phân tích nhận biết công cụ có thể đã được sử dụng.

**Bảng 3: Chữ ký đặc trưng của một số phần mềm giấu tin**

| **Phần mềm** | **Chữ ký**                     | **Vị trí**                                          |
|--------------|--------------------------------|-----------------------------------------------------|
| Hiderman     | Chuỗi ký tự CDN (hex 43 44 4E) | Cuối tệp sau khi nhúng                              |
| Masker       | Chữ ký nhận dạng               | 77 byte cuối của tệp                                |
| JpegX        | Dãy byte 5B 3B 31 53 00        | Thêm vào trước khi nhúng thông điệp ở cuối tệp JPEG |

Có thể sử dụng Hex Editor để kiểm tra các chuỗi byte đặc trưng này. Nếu phát hiện mẫu trùng khớp, có thể nghi ngờ tệp ảnh đã được xử lý bằng phần mềm tương ứng.

Ngoài ra, một số phần mềm như S-Tools còn để lại dấu vết trong bảng màu (Palette). Phần mềm giảm số màu cơ sở xuống khoảng 32 màu rồi tạo ra nhiều mục màu gần giống nhau trong bảng màu. Khi sắp xếp các màu theo độ sáng, có thể phát hiện những nhóm màu có giá trị RGB gần giống nhau nhưng chênh lệch một vài bit. Đây là dấu hiệu hỗ trợ nhận biết ảnh có khả năng đã được giấu tin bằng S-Tools.

**Nhận xét:** Phương pháp này tương đối dễ thực hiện, ít yêu cầu tính toán. Tuy nhiên, cần biết trước chữ ký hoặc đặc điểm của phần mềm; không thể dùng một dấu hiệu đơn lẻ để khẳng định ảnh có giấu tin.

Phân tích cấu trúc tệp đơn giản, nhanh và không cần biết trước thuật toán giấu tin. Tuy nhiên, phương pháp chỉ phát hiện được các cách giấu làm thay đổi hoặc bổ sung cấu trúc tệp; các kỹ thuật nhúng trực tiếp vào điểm ảnh hoặc hệ số DCT thường không để lại dấu hiệu cấu trúc. Ngoài ra, dữ liệu bị mã hóa sẽ không đọc được trực tiếp, và dữ liệu thừa cũng có thể xuất hiện ở tệp hợp lệ nên cần kết hợp thêm các phương pháp khác.

## 2.4.6. So sánh với file gốc

### a) Khái niệm

So sánh với file gốc là phương pháp đối chiếu ảnh nghi ngờ với ảnh gốc để tìm dấu hiệu bị chèn tin hoặc bị can thiệp. Phương pháp thuộc dạng *known cover attack*. Ở dạng này, nhà phân tích có cả đối tượng gốc lẫn đối tượng chứa tin, đem so sánh với nhau và tìm điểm khác biệt.

### b) Cơ sở lý thuyết

Về bản chất, nhúng tin đều làm thay đổi ảnh dù rất nhỏ, vì thuật toán phải sửa giá trị của một số điểm ảnh. Thay đổi này mắt thường khó nhận ra, nhưng khi tính hiệu giá trị từng điểm ảnh giữa hai ảnh thì lộ rõ: ảnh không bị can thiệp cho hiệu bằng 0 ở mọi điểm, còn các điểm khác 0 chính là dấu hiệu bị chèn tin. Vị trí và cách phân bố của các điểm này còn gợi ý cách nhúng (tuần tự hay ngẫu nhiên). Vì vậy, có ảnh gốc làm phân tích dễ hơn nhiều so với chỉ có một ảnh nghi ngờ. Đây cũng là lý do ảnh gốc cần được giữ bí mật: nếu bị lộ, việc so sánh lập tức cho thấy các thay đổi.

### c) Các dấu hiệu so sánh

- **Sự thay đổi giá trị điểm ảnh:* * So sánh giá trị RGB của từng pixel tại cùng vị trí giữa ảnh gốc và ảnh nghi vấn. Nếu xuất hiện nhiều pixel có giá trị thay đổi, đặc biệt ở các bit ít quan trọng nhất (LSB), có thể ảnh đã bị can thiệp để nhúng tin. Có thể sử dụng phép so sánh từng pixel hoặc các chỉ số MSE, PSNR để đánh giá mức độ khác biệt giữa hai ảnh.
- MSE (Mean Squared Error): là trung bình của bình phương các sai số, tức là sự khác biệt giữa các ước lượng và những gì được đánh giá.
- PSNR (Peak Signal-to-Noise Ratio): là tỉ lệ giữa giá trị năng lượng tối đa của một tín hiệu và năng lượng nhiễu ảnh hưởng đến độ chính xác của thông tin.
- **Sự thay đổi kích thước tệp:** So sánh dung lượng của hai tệp ảnh. Nếu ảnh nghi vấn có dung lượng tăng hoặc giảm bất thường, đây có thể là dấu hiệu dữ liệu đã được thêm vào hoặc ảnh đã bị xử lý lại. Tuy nhiên, dung lượng thay đổi cũng có thể do quá trình nén hoặc chuyển đổi định dạng, không nhất thiết là do giấu tin.
- **Sự thay đổi số lượng màu duy nhất:** Đếm số lượng màu khác nhau xuất hiện trong ảnh gốc và ảnh nghi vấn rồi đối chiếu kết quả. Nếu số lượng màu tăng hoặc giảm đáng kể, có thể phần mềm đã thay đổi giá trị màu hoặc tạo thêm các màu gần giống nhau để phục vụ việc nhúng dữ liệu. Dấu hiệu này đặc biệt đáng chú ý đối với ảnh sử dụng bảng màu (Palette).
- **Phát hiện vùng trống được thêm vào (Padding):** So sánh kích thước và bố cục của hai ảnh để tìm những vùng trống xuất hiện thêm. Một số phần mềm giấu tin có thể thêm vùng đệm, chẳng hạn các dải màu đen ở cạnh ảnh, khi kích thước ảnh không đáp ứng yêu cầu nhúng tin. Những vùng này có thể là dấu hiệu cho thấy ảnh đã được phần mềm xử lý trước khi giấu tin.

## 2.4.7. Phân tích thống kê bằng kiểm định Chi-square

### a) Khái niệm

Phân tích thống kê dựa trên nguyên lý: quá trình nhúng thông điệp bí mật luôn làm thay đổi các đặc trưng thống kê tự nhiên của ảnh cover. Bằng cách nghiên cứu sâu cơ chế nhúng, nhà phân tích có thể tính toán các tham số thống kê để phát hiện sự tồn tại của tin giấu. Có 2 cơ chế nhúng trong miền không gian (Spatial Domain):

- **LSB replacement:** Bit ít quan trọng nhất của điểm ảnh bị thay thế trực tiếp bởi bit tin giấu. Nhúng có thể thực hiện nối tiếp (sequential - từ pixel đầu tiên đến hết) hoặc ngẫu nhiên (randomized - phân tán vị trí nhúng).
- **LSB matching:** Giá trị điểm ảnh được cộng hoặc trừ 1 một cách ngẫu nhiên để làm cho bit LSB khớp với bit tin giấu.

Trong hai cơ chế trên, kiểm định Chi-square chủ yếu nhắm vào LSB replacement. Đây là phương pháp phát hiện giấu tin LSB dựa trên sự thay đổi tần suất xuất hiện của các giá trị điểm ảnh. Với ảnh xám có 256 mức độ sáng từ 0 đến 255, các giá trị được chia thành 128 cặp (2i, 2i+1), với i = 0, 1, …, 127, trong đó hai giá trị trong mỗi cặp chỉ khác nhau ở bit cuối cùng (LSB).

### b) Nguyên lý phát hiện

Phương pháp dựa trên các cặp giá trị (Pairs of Values, PoV): những mức xám chỉ khác nhau ở bit LSB, và chúng hoán đổi cho nhau khi nhúng tin. Chẳng hạn, ảnh xám 256 mức được chia thành 128 cặp (0,1), (2,3), …, (254,255). Khi nhúng bằng LSB replacement, giá trị điểm ảnh chỉ đổi trong phạm vi cùng một cặp, nên tổng số điểm ảnh của mỗi cặp không đổi.

Thông điệp thường đã được mã hóa nên bit 0 và bit 1 xuất hiện gần ngang nhau. Vì vậy, việc nhúng có xu hướng kéo tần suất của hai giá trị trong mỗi cặp về gần giá trị trung bình chung. Ở ảnh chưa giấu tin, hai tần suất này thường chênh lệch rõ rệt.

**Ví dụ:** cặp (100, 101) trong ảnh gốc có h(100) = 900 và h(101) = 300. Nếu nhúng tin vào toàn bộ 1200 điểm ảnh này thì cả hai giá trị đều xấp xỉ 600.

Phương pháp dùng kiểm định Chi-square để đo hai tần suất trong các cặp gần nhau đến mức nào. Kết quả là một xác suất ảnh có chứa tin giấu: xác suất gần 1 cho thấy ảnh nhiều khả năng đã nhúng LSB, gần 0 thì chưa phát hiện dấu hiệu nhúng. Phương pháp không cần ảnh gốc để so sánh.

**Hạn chế:** phương pháp chủ yếu phù hợp với LSB replacement. Nó cho kết quả rất tin cậy khi biết vị trí thông điệp được đặt, ví dụ nhúng tuần tự. Với thông điệp rải ngẫu nhiên thì cần áp dụng phiên bản mở rộng trên từng phần nhỏ của ảnh. Kết quả cũng có thể sai nếu ảnh có đặc điểm thống kê bất thường hoặc đã qua chỉnh sửa. Một nghiên cứu gần đây cũng cho thấy tấn công thống kê trong miền không gian hầu như không phát hiện được dữ liệu nhúng trong miền tần số (DCT).

### c) Các kỹ thuật phát hiện giấu tin khác

Ngoài Chi-square, còn nhiều kỹ thuật phát hiện giấu tin khác. Các kỹ thuật này phức tạp hơn về toán học hoặc cần mô hình học máy, nên nhóm chỉ giới thiệu ý chính. Điểm chung là chúng đều dựa vào việc nhúng tin làm thay đổi tính chất thống kê của ảnh.

#### 1. Raw Quick Pair (RQP)

Phương pháp áp dụng cho ảnh màu 24 bit. Ý tưởng là đếm số cặp màu chỉ khác nhau ở bit LSB. Khi nhúng tin bằng LSB, số cặp màu này tăng lên so với ảnh chưa giấu tin, từ đó có thể nhận ra ảnh đã bị nhúng. Ưu điểm là vẫn đạt độ tin cậy cao ngay cả khi lượng tin nhúng nhỏ (khoảng 0,1–0,3 bpp).

#### 2. RS steganalysis và Sample Pair Analysis

RS steganalysis: chia ảnh thành các nhóm pixel nhỏ, sau đó lật bit LSB của nhóm theo một mặt nạ rồi so sánh độ nhiễu trước và sau khi lật. Nếu độ nhiễu tăng, nhóm được xếp vào loại "regular". Nếu độ nhiễu giảm, nhóm thuộc loại "singular". Tỷ lệ giữa hai loại nhóm này thay đổi khi ảnh có chứa tin, nhờ đó phát hiện được giấu tin. Theo bài khảo sát, RS cho kết quả tin cậy hơn Chi-square.

Sample Pair Analysis: cùng hướng với RS, nhưng dùng mô hình toán học về các cặp mẫu (pixel) để ước lượng độ dài thông điệp đã nhúng.

#### 3. Phân tích biểu đồ (histogram)

Nhóm phương pháp này quan sát sự thay đổi của biểu đồ tần suất khi ảnh bị nhúng tin. Sử dụng hệ số dịch chuyển giữa các biểu đồ của ảnh hiệu để đo mức tương quan giữa mặt phẳng LSB và các mặt phẳng bit còn lại. Tỷ lệ phát hiện trung bình tối đa đạt 96,03%. Chen và cộng sự dùng hàm đặc trưng của biểu đồ hiệu số (DHCF, DHCFM) kết hợp với bộ phân loại để phát hiện kỹ thuật LSB matching.

#### 4. Pairs Analysis và Rate-distortion

Pairs Analysis: dành cho ảnh palette 8 bit. Phương pháp phân tích cấu trúc các cặp màu trong bảng màu để ước lượng độ dài thông điệp. Rate-distortion: dựa trên nhận xét rằng nhúng tin làm tăng entropy của ảnh và gây ra một biến dạng nhỏ. Hai đại lượng này được dùng làm đặc trưng để huấn luyện bộ phân loại Bayes.

#### 5. Spread spectrum

Phương pháp dành cho ảnh được giấu tin bằng kỹ thuật phổ rộng. Phương pháp dùng hàm đặc trưng của biểu đồ (HCF) và trọng tâm của hàm này để nhận biết ảnh có chứa tin. Với tỷ lệ nhúng 1 bpp, tỷ lệ phát hiện đạt 94,68% khi biết trước phương pháp nhúng và 95,89% khi chưa biết.

---

[← 2.3. Cài đặt công cụ giấu tin](04-cai-dat-giau-tin.md) · [Mục lục](../README.md) · [2.5. Cài đặt công cụ phát hiện →](06-cai-dat-phat-hien.md)
