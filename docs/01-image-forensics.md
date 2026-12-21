# CHƯƠNG 1: GIỚI THIỆU VỀ IMAGE FORENSICS

## 1.1. Tổng quan về đề tài

### 1.1.1. Lý do chọn đề tài

Ngày nay ảnh số được dùng ở khắp nơi, từ báo chí, giáo dục đến an ninh mạng. Nhưng việc chỉnh sửa ảnh cũng ngày càng dễ. Chỉ cần Photoshop hoặc một ứng dụng trên điện thoại là có thể cắt ghép, xóa hay chèn thêm đối tượng vào ảnh. Gần đây, Deepfake và các mô hình AI còn tạo được những bức ảnh trông rất thật nhưng chưa từng xảy ra. Vì vậy, ảnh dễ bị dùng để lan truyền tin giả, lừa đảo hay mạo danh, và người xem khó biết nên tin ảnh nào.

Image Forensics (giám định ảnh số) được dùng để kiểm tra những vấn đề này. Lĩnh vực này giúp xác định một bức ảnh có bị chỉnh sửa hay không, đồng thời tìm ra dữ liệu bị giấu trong ảnh. Nó được dùng trong điều tra, tìm bằng chứng gian lận, an toàn thông tin và cả các cuộc thi CTF.

Qua đề tài này, nhóm muốn tìm hiểu các khái niệm và kỹ thuật cơ bản của Image Forensics, làm quen với những công cụ như ExifTool, Binwalk, Steghide, ELA, rồi tự làm thực nghiệm bằng Python để hiểu rõ hơn cách các phương pháp hoạt động và giới hạn của chúng. Vì vậy nhóm chọn đề tài **"Tìm hiểu Forensics trong ảnh (Image Forensics)"**.

### 1.1.2. Mục tiêu của đề tài

Mục tiêu chính của đề tài là nghiên cứu và tìm hiểu một cách hệ thống về Forensics trong ảnh, bao gồm các khái niệm cơ bản, kỹ thuật phân tích, công cụ hỗ trợ và quy trình thực hiện. Qua đó, nắm được cách đánh giá tính xác thực, xác định nguồn gốc, phát hiện dấu hiệu chỉnh sửa và nhận diện nội dung ẩn bên trong hình ảnh kỹ thuật số.

Để đạt được mục tiêu trên, đề tài đề ra các mục tiêu cụ thể như sau:

- Tìm hiểu cơ sở lý thuyết: Nghiên cứu khái niệm, vai trò, ứng dụng và các kỹ thuật cơ bản trong Image Forensics.
- Nghiên cứu các kỹ thuật phân tích ảnh: Tìm hiểu phương pháp phân tích Metadata, Error Level Analysis (ELA) và kỹ thuật phát hiện dữ liệu giấu tin trong hình ảnh.
- Tìm hiểu công cụ hỗ trợ: Sử dụng một số công cụ như ExifTool, Binwalk và Steghide để phân tích thông tin, kiểm tra và phát hiện dữ liệu bất thường trong ảnh.
- Thực hiện thực nghiệm và đánh giá: Tiến hành phân tích một số hình ảnh cụ thể, quan sát kết quả và đánh giá ưu điểm, hạn chế của từng phương pháp được sử dụng.

### 1.1.3. Đối tượng và phạm vi nghiên cứu

#### a) Đối tượng nghiên cứu

Đề tài tập trung nghiên cứu các đối tượng sau:

- Ảnh số tĩnh: Chủ yếu là ảnh tĩnh ở các định dạng phổ biến như JPEG và PNG.
- Các kỹ thuật Forensics trong ảnh: Phân tích Metadata, cấu trúc tệp tin, dữ liệu pixel, phát hiện chỉnh sửa và dữ liệu ẩn trong ảnh.
- Các dạng giả mạo và can thiệp phổ biến: Chỉnh sửa, cắt ghép, sao chép vùng ảnh (Copy-Move), thêm hoặc xóa đối tượng và giấu tin (Steganography).
- Hình ảnh AI và Deepfake: Tìm hiểu tổng quan về hình ảnh do AI tạo ra và một số hướng xác minh nguồn gốc hình ảnh.
- Công cụ phân tích: ExifTool, Binwalk, Steghide, zsteg, Forensically và FotoForensics.

#### b) Phạm vi nghiên cứu

Về nội dung:

- Tập trung tìm hiểu các kiến thức nền tảng và kỹ thuật phổ biến trong Image Forensics.
- Trình bày nguyên lý hoạt động, dấu hiệu nhận biết, ưu điểm và hạn chế của các phương pháp phân tích.
- Tìm hiểu quy trình phân tích hình ảnh cơ bản, từ bảo toàn dữ liệu đến đánh giá và báo cáo kết quả.

Về không gian: Đề tài được thực hiện tại Học viện Kỹ thuật Mật mã, do Nhóm 13 thực hiện trong khuôn khổ học tập và nghiên cứu môn học.

Về thời gian: Từ 10/2026 đến 12/2026

## 1.2. Giới thiệu về Image Forensics

Trong thời đại công nghệ số phát triển mạnh mẽ, hình ảnh kỹ thuật số đã trở thành một phần không thể thiếu trong đời sống con người. Hình ảnh được sử dụng rộng rãi trong nhiều lĩnh vực như truyền thông, mạng xã hội, giáo dục, y tế, kinh doanh và các hoạt động pháp lý. Với sự phát triển của các thiết bị ghi hình, phần mềm chỉnh sửa ảnh và công nghệ trí tuệ nhân tạo (AI), việc tạo ra, lưu trữ và chia sẻ hình ảnh ngày càng trở nên dễ dàng. Tuy nhiên, sự lan tràn này cũng đi kèm với một thách thức lớn: nguy cơ ngày càng tăng của việc hình ảnh bị giả mạo, chỉnh sửa sai lệch hoặc sử dụng cho mục đích không chính đáng. Trong bối cảnh đó, Image Forensics nổi lên như một lĩnh vực khoa học pháp y quan trọng, cung cấp các công cụ và phương pháp để giải quyết những thách thức này. Thực tế, một bức ảnh được sử dụng làm bằng chứng trong vụ án hình sự có thể chứa những thông tin quan trọng, nhưng liệu nó có thực sự phản ánh sự thật? Hoặc trong một cuộc tranh cãi chính trị, một deepfake có thể lan truyền thông tin sai lệch, gây ảnh hưởng đến dư luận. Image Forensics đóng vai trò then chốt trong việc xác minh tính xác thực của những hình ảnh này, đảm bảo rằng chúng không bị sử dụng để lừa dối hoặc gây hại.

Image Forensics (giám định ảnh số) là một nhánh của khoa học pháp y kỹ thuật số (Digital Forensics), tập trung vào việc sử dụng các phương pháp khoa học và kỹ thuật số để phân tích, xác minh và đánh giá hình ảnh kỹ thuật số. Mục tiêu chính của lĩnh vực này là xác định nguồn gốc của ảnh, đánh giá mức độ toàn vẹn và phát hiện các dấu hiệu chỉnh sửa, giả mạo hoặc thao túng nội dung. Khác với các phương pháp kiểm tra truyền thống dựa trên cảm quan của con người, image forensics khai thác các đặc điểm kỹ thuật và dấu vết nội tại được hình thành trong quá trình tạo ảnh, lưu trữ và xử lý ảnh. Những dấu vết này thường không dễ nhận biết bằng mắt thường nhưng có thể được phát hiện thông qua các phương pháp phân tích chuyên biệt.

Xét về phạm vi nghiên cứu, Image Forensics có mối liên hệ chặt chẽ với các lĩnh vực như xử lý ảnh, và Computer Vision, nhưng mục tiêu nghiên cứu có sự khác biệt. Nếu xử lý ảnh tập trung vào việc cải thiện chất lượng hình ảnh, thay đổi hoặc nâng cao khả năng hiển thị của hình ảnh, còn Image Forensics lại tập trung tìm kiếm những dấu vết và bằng chứng ẩn giấu trong hình ảnh để khám phá sự thật đằng sau chúng. Đôi khi, chúng ta có thể gặp Image Forensics được gọi bằng những cái tên khác, chẳng hạn như Digital Image Forensics hoặc Forensics Image Analysis, nhưng về cơ bản chúng đều đề cập đến cùng một lĩnh vực.

Về phương pháp tiếp cận trong image forensics có thể được chia thành hai hướng chính: active forensics và passive forensics. Active Forensics sử dụng các thông tin xác thực được tích hợp vào hình ảnh ngay từ đầu, chẳng hạn như watermark (hình mờ) hoặc chữ ký số, nhằm hỗ trợ kiểm tra nguồn gốc và phát hiện sự thay đổi nội dung. Trong khi đó, Passive Forensics không yêu cầu hình ảnh phải được gắn thông tin xác thực từ trước mà dựa vào việc phân tích các đặc điểm nội tại của ảnh như cấu trúc pixel, dấu vết nén, nhiễu ảnh và đặc điểm cảm biến camera để phát hiện những bất thường. Trong thực tế, phương pháp thụ động có ý nghĩa đặc biệt quan trọng vì nhiều hình ảnh được thu thập từ Internet, mạng xã hội hoặc các thiết bị không xác định nguồn gốc.

Phạm vi ứng dụng của Image Forensics rất rộng lớn và đa dạng. Nó bao gồm việc phân tích cả hình ảnh tĩnh (như ảnh chụp từ máy ảnh, ảnh quét, ảnh chụp màn hình) và hình ảnh động (như video và hoạt hình). Các hình ảnh này có thể đến từ nhiều nguồn khác nhau, từ máy ảnh an ninh và camera giám sát đến điện thoại thông minh và thiết bị y tế. Do đó, Image Forensics được ứng dụng trong nhiều lĩnh vực khác nhau, bao gồm pháp luật (trong các cuộc điều tra hình sự và làm chứng cứ tại tòa), báo chí (để xác minh tính xác thực của hình ảnh tin tức), bảo hiểm (để điều tra gian lận), an ninh (trong giám sát và nhận dạng), quân sự (trong tình báo và phân tích hình ảnh vệ tinh), y học (để phân tích hình ảnh y tế) và nghiên cứu khoa học (để xác minh dữ liệu hình ảnh).

Thông qua các phương pháp phân tích, Image Forensics có thể hỗ trợ giải đáp nhiều vấn đề quan trọng như: hình ảnh có phải là bản gốc hay không; hình ảnh có bị chỉnh sửa, cắt ghép hoặc làm giả hay không; những vùng nào trong ảnh có dấu hiệu bất thường; hình ảnh được tạo ra từ thiết bị nào; thông tin về thời gian, vị trí chụp có đáng tin cậy hay không; và liệu trong hình ảnh có chứa những dữ liệu được che giấu bằng kỹ thuật giấu tin (Steganography) hay không.

Nhìn chung, image forensics đóng vai trò cầu nối giữa khoa học pháp chứng truyền thống và các cách thức mới trong kỷ nguyên số. Bằng cách khai thác các dấu vết kỹ thuật ẩn chứa trong ảnh số, lĩnh vực này góp phần nâng cao khả năng đánh giá tính xác thực của hình ảnh, từ đó hỗ trợ hiệu quả cho các hoạt động điều tra, pháp lý và truyền thông trong bối cảnh xã hội ngày càng phụ thuộc vào thông tin trực quan.

## 1.3. Mục tiêu của Image Forensics

Image Forensics, như một lĩnh vực khoa học pháp y, hướng đến việc đạt được một số mục tiêu chính, mỗi mục tiêu đóng vai trò quan trọng trong việc xác định sự thật đằng sau một hình ảnh kỹ thuật số:

- Xác định tính xác thực: Mục tiêu này nhằm xác định hình ảnh là bản ghi trung thực của một sự kiện có thật, không phải sản phẩm giả mạo, có bị chỉnh sửa hoặc làm sai lệch thông tin trong quá trình xử lý hay không. Quan trọng để đảm bảo tính chính xác trong các vụ án pháp lý.
- Xác định nguồn gốc: Image Forensics hỗ trợ xác định nguồn tạo ảnh, tìm ra thiết bị ghi hình, phần mềm hoặc người đã tạo hoặc xử lý hình ảnh. Giúp thiết lập bối cảnh, xác minh tính xác thực và truy tìm trách nhiệm.
- Phát hiện chỉnh sửa và giả mạo: Image Forensics hướng đến việc phát hiện những dấu hiệu bất thường xuất hiện khi hình ảnh bị can thiệp bằng các phần mềm chỉnh sửa. Tìm dấu hiệu hình ảnh đã bị thay đổi, cắt ghép, hoặc chỉnh sửa. Bảo vệ khỏi các hình thức thao túng hình ảnh tinh vi.
- Phân tích tính toàn vẹn: Tập trung vào việc xác định hình ảnh có bị thay đổi nội dung sau khi tạo hay không. Đảm bảo rằng hình ảnh không bị can thiệp sau khi được thu thập hoặc lưu trữ.
- Tìm kiếm thông tin ẩn: Image Forensics còn hướng đến việc kiểm tra sự tồn tại của những dữ liệu được che giấu bên trong hình ảnh bằng kỹ thuật giấu tin (Steganography). Phát hiện và trích xuất thông điệp bí mật, watermark hoặc dữ liệu ẩn khác. Khám phá thông tin có thể không nhìn thấy được bằng mắt thường.
- Hỗ trợ quá trình điều tra: Tổng hợp kết quả kiểm tra và phân tích để đưa ra nhận định về hình ảnh, đặc biệt là khả năng tồn tại dữ liệu ẩn. Qua đó, hỗ trợ quá trình xác minh thông tin và đánh giá hình ảnh trong lĩnh vực điều tra số.

Tóm lại, mục tiêu của Image Forensics không chỉ dừng lại ở việc phát hiện hình ảnh bị chỉnh sửa hay giả mạo. Chúng bao gồm việc khám phá toàn bộ bối cảnh của hình ảnh và tìm kiếm bất kỳ thông tin ẩn nào, đảm bảo tính công bằng và chính xác trong nhiều lĩnh vực.

## 1.4. Các kỹ thuật cơ bản

Trong lĩnh vực Image Forensics, việc phân tích và xác minh xác thực của hình ảnh kỹ thuật số không chỉ dựa vào một phương pháp duy nhất, mà là một tập hợp đa dạng các kỹ thuật khoa học và kỹ thuật số, mỗi kỹ thuật được thiết kế để khám phá một khía cạnh cụ thể của hình ảnh. Từ việc xác định nguồn gốc đến việc phát hiện các dấu hiệu chỉnh sửa tinh vi, những kỹ thuật này tạo nên nền tảng vững chắc cho việc phân tích pháp y hình ảnh.

### 1.4.1. Nhận diện nguồn (Source Identification)

Nhận diện nguồn được xem là một trong những phương pháp hiệu quả nhất để xác minh mù (blind) tính xác thực và tính toàn vẹn của hình ảnh kỹ thuật số. Kỹ thuật này nhằm xác định loại thiết bị hoặc phương tiện đã tạo ra hình ảnh, chẳng hạn như máy ảnh kỹ thuật số, máy quét hoặc ảnh đồ họa máy tính sinh ra. Ngoài ra, nhận diện nguồn còn có thể giúp xác định hãng sản xuất, dòng thiết bị và trong một số trường hợp là thiết bị cụ thể đã tạo ra hình ảnh.

Kỹ thuật nhận diện nguồn thường dựa trên việc phân tích các đặc điểm như cấu trúc điểm ảnh (Pixel), nhiễu cảm biến, đặc trưng màu sắc, dấu hiệu nén và thông tin được lưu trữ trong tệp hình ảnh. Thông qua việc so sánh những đặc điểm này với dữ liệu tham chiếu từ các thiết bị hoặc nguồn đã biết, người phân tích có thể đánh giá khả năng hình ảnh được tạo ra từ một thiết bị hoặc phần mềm cụ thể.

Ví dụ, một bức ảnh tuyên bố được chụp bằng iPhone nhưng lại mang đặc trưng nén của máy Canon có thể hé lộ sự dối trá. Dù vậy, các công cụ chỉnh sửa tinh vi ngày nay đang cố xóa nhòa những dấu vết này. Để đối phó, trí tuệ nhân tạo với kỹ thuật học sâu được sử dụng để lật tẩy những chi tiết mà mắt thường không thể thấy.

Kỹ thuật này giúp xác định và đánh giá nguồn gốc của hình ảnh kỹ thuật số, hỗ trợ kiểm tra tính xác thực, phát hiện những dấu hiệu bất thường và cung cấp thêm căn cứ trong quá trình điều tra số.

### 1.4.2. Xác thực hình ảnh (Image Authentication)

Xác thực hình ảnh là tấm khiên nhằm kiểm tra và đánh giá tính xác thực, tính toàn vẹn của hình ảnh kỹ thuật số. Kỹ thuật này tập trung xác định xem hình ảnh hoặc video bị nghi ngờ có phải là đại diện chính xác của dữ liệu gốc theo một số tiêu chí xác định hay không. Đồng thời, quá trình này còn hỗ trợ xác định nguồn gốc và đánh giá mức độ đáng tin cậy của hình ảnh và video.

Các phương pháp chia thành hai nhóm:

- Chủ động (active / non-blind): cần nhúng thông tin trước vào ảnh tại thời điểm tạo, gồm chữ ký số (digital signature) và thủy vân số (digital watermarking), đặc biệt thủy vân dễ vỡ (fragile watermark) để phát hiện và định vị vùng bị sửa. Nhược điểm là phải có thiết bị hoặc quy trình hỗ trợ từ đầu nên khó áp dụng rộng.
- Thụ động (passive / blind): không cần thông tin nhúng sẵn, chỉ dựa vào các đặc tính nội tại của ảnh như nhiễu, nén, ánh sáng, thống kê ảnh tự nhiên. Đây là hướng chính của pháp y ảnh.

Kỹ thuật này giữ vai trò then chốt trong việc duy trì hình ảnh như một chứng nhân đáng tin cậy, đặc biệt trong các lĩnh vực như điều tra số, báo chí, pháp luật và an ninh thông tin.

### 1.4.3. Phát hiện chỉnh sửa (Tamper Detection)

Phát hiện chỉnh sửa là kỹ thuật được sử dụng trong Image Forensics nhằm xác định những dấu hiệu cho thấy hình ảnh kỹ thuật số đã bị can thiệp hoặc thay đổi so với nội dung ban đầu. Khác với xác thực hình ảnh tập trung đánh giá tính xác thực và tính toàn vẹn của toàn bộ hình ảnh, kỹ thuật này chú trọng phân tích các khu vực có dấu hiệu bất thường để phát hiện những thao tác chỉnh sửa như sao chép và di chuyển vùng ảnh (Copy-Move), ghép các vùng ảnh từ nhiều nguồn khác nhau (Image Splicing) hoặc thêm, xóa các đối tượng trong hình ảnh.

Các dạng giả mạo phổ biến:

- Copy-move: sao chép một vùng rồi dán sang vị trí khác trong cùng ảnh.
- Splicing: ghép vùng từ ảnh khác vào.
- Xóa/vá đối tượng (inpainting) và retouching.
- Gần đây là nội dung do AI/GAN/deepfake sinh ra.

Dấu vết thường dùng:

- Bất thường trong nén JPEG (nén hai lần, JPEG ghost, lệch lưới khối).
- Không nhất quán của nhiễu, mẫu CFA, hướng ánh sáng, bóng đổ.
- Vùng giống nhau bất thường (với copy-move).

Không chỉ dừng ở việc phát hiện, kỹ thuật này còn xác định loại chỉnh sửa và mức độ ảnh hưởng, đóng vai trò sống còn trong việc ngăn chặn những lời nói dối bằng hình ảnh lan truyền.

### 1.4.4. Phân tích Metadata (Metadata Analysis)

Phân tích Metadata (Metadata Analysis) là kỹ thuật kiểm tra các dữ liệu mô tả được lưu trữ bên trong tệp hình ảnh, thay vì nằm trong nội dung điểm ảnh (Pixel). Những dữ liệu này cung cấp thông tin liên quan đến đặc điểm, nguồn gốc và quá trình xử lý hình ảnh. Thông qua việc phân tích và đối chiếu Metadata, người thực hiện có thể hỗ trợ xác định thiết bị tạo ảnh, thời gian chụp, vị trí địa lý, phần mềm xử lý cũng như phát hiện những dấu hiệu bất thường có thể liên quan đến quá trình chỉnh sửa hình ảnh.

Chẳng hạn, một bức ảnh lan truyền trên mạng xã hội tuyên bố là “chụp tại hiện trường” nhưng metadata tiết lộ nó được tạo cách đó hàng tháng ở nơi khác. Bằng cách so sánh thông tin này với bối cảnh thực tế, chuyên gia có thể phát hiện mâu thuẫn hoặc dấu hiệu giả mạo.

Kỹ thuật này không chỉ bảo vệ quyền sở hữu trí tuệ mà còn là công cụ sắc bén trong điều tra, giúp làm sáng tỏ những bí ẩn mà mắt thường bỏ qua.

### 1.4.5. Phát hiện Steganography (Steganography Detection)

Steganography là nghệ thuật và khoa học về việc giấu thông điệp, hình ảnh, hoặc dữ liệu trong một thông điệp khác, hình ảnh khác hoặc dữ liệu khác. Thông thường, thông điệp ẩn sẽ được ẩn dấu trong một ảnh, một bài viết, một đoạn văn bản, hay thậm chí là một danh sách mua sắm.

Phát hiện Steganography là giải pháp công nghệ dùng để nhận diện và phát hiện thông tin bị che giấu trong dữ liệu số như hình ảnh, âm thanh hoặc tài liệu. Đối với hình ảnh kỹ thuật số, kỹ thuật này tập trung phân tích những đặc điểm bất thường trong cấu trúc điểm ảnh, giá trị màu sắc, dữ liệu thống kê và các thành phần của tệp hình ảnh để phát hiện sự tồn tại của thông tin ẩn.

Quá trình phát hiện dữ liệu được giấu thường dựa trên việc phân tích sự thay đổi trong giá trị điểm ảnh, phân bố màu sắc và các đặc điểm thống kê của hình ảnh. Ngoài ra, người phân tích có thể kiểm tra những bất thường trong cấu trúc nén của các định dạng ảnh như JPEG. Một số phương pháp còn sử dụng phân tích Histogram để đánh giá sự phân bố giá trị màu sắc và phát hiện những sai lệch có thể liên quan đến quá trình giấu tin.

Ví dụ, một hình ảnh được chia sẻ trên Internet có thể chứa dữ liệu được nhúng vào các thành phần của hình ảnh bằng kỹ thuật LSB (Least Significant Bit – Bit ít quan trọng nhất). Mặc dù hình ảnh vẫn có thể hiển thị bình thường và khó nhận biết sự khác biệt bằng mắt thường, quá trình phân tích các đặc điểm thống kê và cấu trúc dữ liệu có thể giúp phát hiện dấu hiệu tồn tại của thông tin được che giấu.

Kỹ thuật này không chỉ bảo vệ quyền sở hữu trí tuệ mà còn là công cụ sắc bén trong điều tra, giúp làm sáng tỏ những bí ẩn mà mắt thường bỏ qua.

---

[Mục lục](../README.md) · [2.1. Kỹ thuật giấu tin trong ảnh →](02-giau-tin-trong-anh.md)
