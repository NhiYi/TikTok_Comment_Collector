
# TikTok Comment Collector

## 1. Giới thiệu dự án

TikTok Comment Collector là công cụ được phát triển bằng Python nhằm hỗ trợ thu thập, xử lý và phân tích dữ liệu bình luận tiếng Việt công khai trên nền tảng TikTok.

Dự án tập trung vào việc nhận diện các từ viết tắt, tiếng lóng, teencode và ngôn ngữ không chính thức được sử dụng phổ biến trên mạng xã hội.

## 2. Mục tiêu dự án

- Thu thập dữ liệu bình luận tiếng Việt trên TikTok.
- Xây dựng bộ dữ liệu phục vụ học tập và nghiên cứu.
- Nhận diện các từ viết tắt và tiếng lóng tiếng Việt.
- Thống kê tần suất xuất hiện của các từ viết tắt.
- Hỗ trợ phân tích xu hướng sử dụng ngôn ngữ trên mạng xã hội.
- Xuất dữ liệu dưới định dạng CSV và Excel.

## 3. Chức năng chính

- Thu thập bình luận công khai hiển thị trên TikTok.
- Thu thập bình luận từ danh sách đường dẫn video.
- Đọc và xử lý dữ liệu từ các file CSV.
- Làm sạch dữ liệu.
- Loại bỏ bình luận trùng lặp.
- Nhận diện từ viết tắt tiếng Việt.
- Hiển thị nghĩa tham khảo của từ viết tắt.
- Lọc bình luận theo thời gian khi có ngày đăng hợp lệ.
- Thống kê tần suất xuất hiện của từ viết tắt.
- Xuất kết quả ra file Excel.
- Tự động đặt tên file kết quả theo ngày giờ thực hiện.

## 4. Công nghệ sử dụng

| Công nghệ | Mục đích sử dụng |
| --- | --- |
| Python 3.13 | Ngôn ngữ lập trình chính |
| Playwright | Tự động hóa trình duyệt |
| Pandas | Xử lý và phân tích dữ liệu |
| Openpyxl | Xuất dữ liệu ra file Excel |
| Regex | Nhận diện từ viết tắt |
| Visual Studio Code | Môi trường phát triển |
| Git và GitHub | Quản lý mã nguồn |

## 5. Cấu trúc thư mục

    TikTok-Comment-Collector/
    ├── du_lieu_csv/
    ├── output/
    ├── logs/
    ├── collect_comments.py
    ├── config.py
    ├── main.py
    ├── video_urls.txt
    ├── requirements.txt
    ├── README.md
    └── .gitignore

### Mô tả các thành phần

| Thành phần | Mô tả |
| --- | --- |
| du_lieu_csv/ | Lưu trữ dữ liệu bình luận dạng CSV |
| output/ | Lưu trữ kết quả xuất Excel |
| logs/ | Thư mục dành cho nhật ký xử lý |
| collect_comments.py | Chương trình thu thập bình luận |
| config.py | Cấu hình các thông số của dự án |
| main.py | Làm sạch, lọc và phân tích dữ liệu |
| video_urls.txt | Danh sách đường dẫn video TikTok |
| requirements.txt | Danh sách thư viện cần thiết |
| README.md | Tài liệu giới thiệu và hướng dẫn sử dụng |
| .gitignore | Cấu hình loại trừ các file không đưa lên GitHub |

## 6. Hướng dẫn cài đặt

### Bước 1: Sao chép Repository

    git clone https://github.com/NhiYi/TikTok-Comment-Collector.git

### Bước 2: Di chuyển vào thư mục dự án

    cd TikTok-Comment-Collector

### Bước 3: Cài đặt các thư viện

    python -m pip install -r requirements.txt

### Bước 4: Cài đặt trình duyệt Chromium

    python -m playwright install chromium

## 7. Hướng dẫn sử dụng

### Bước 1: Chuẩn bị danh sách video TikTok

Tạo file video_urls.txt tại thư mục gốc của dự án.

Thêm các đường dẫn video TikTok công khai, mỗi đường dẫn nằm trên một dòng.

### Bước 2: Thu thập bình luận

Chạy chương trình:

    python collect_comments.py

Dữ liệu bình luận thu thập được sẽ được lưu vào thư mục du_lieu_csv và xuất Excel vào thư mục output.

### Bước 3: Xử lý và phân tích dữ liệu

Đảm bảo dữ liệu CSV có đầy đủ nội dung và ngày đăng bình luận hợp lệ.

Chạy chương trình:

    python main.py

### Bước 4: Kiểm tra kết quả

Mở thư mục output để xem các file Excel đã được tạo.

## 8. Phạm vi nghiên cứu

| Tiêu chí | Nội dung |
| --- | --- |
| Nguồn dữ liệu | Bình luận công khai trên TikTok |
| Ngôn ngữ mục tiêu | Tiếng Việt |
| Thời gian bắt đầu | 24/11/2021 |
| Thời gian kết thúc | 24/11/2026 |
| Phạm vi thời gian | 5 năm |
| Đối tượng nghiên cứu | Từ viết tắt, tiếng lóng và teencode |
| Số lượng dữ liệu | Phụ thuộc khả năng thu thập thực tế |
| Định dạng đầu ra | CSV, Excel (.xlsx) |
| Mục đích | Học tập và nghiên cứu |

## 9. Ví dụ từ viết tắt

| STT | Từ viết tắt | Nghĩa tham khảo |
| --- | --- | --- |
| 1 | ngta | Người ta |
| 2 | cx | Cũng |
| 3 | ko | Không |
| 4 | mik | Mình |
| 5 | mn | Mọi người |
| 6 | bt | Biết, bình thường |
| 7 | đc | Được |
| 8 | hnay | Hôm nay |
| 9 | thik | Thích |
| 10 | iu | Yêu |
| 11 | nma | Nhưng mà |
| 12 | trc | Trước |
| 13 | ny | Người yêu |
| 14 | nyc | Người yêu cũ |
| 15 | bth | Bình thường |

Nghĩa của các từ viết tắt có thể thay đổi tùy theo ngữ cảnh sử dụng.

## 10. Kết quả đầu ra

File Excel sau khi xử lý dữ liệu bao gồm hai sheet:

### Sheet 1: Binh_luan

- Mã bình luận.
- Đường dẫn video.
- Ngày đăng bình luận.
- Nội dung bình luận.
- Từ viết tắt được nhận diện.
- Nghĩa tham khảo.
- Số lượng từ viết tắt khác nhau.

### Sheet 2: Thong_ke

- Từ viết tắt.
- Tần suất xuất hiện.
- Nghĩa tham khảo.

## 11. Tiến độ phát triển

- [x] Thiết lập môi trường Python.
- [x] Xây dựng cấu trúc dự án.
- [x] Đọc và xử lý dữ liệu CSV.
- [x] Xây dựng từ điển từ viết tắt tiếng Việt.
- [x] Làm sạch dữ liệu và loại bỏ trùng lặp.
- [x] Xây dựng chức năng lọc theo thời gian.
- [x] Thống kê tần suất từ viết tắt.
- [x] Xuất dữ liệu ra Excel.
- [x] Tích hợp Playwright và kiểm tra kết nối TikTok.
- [ ] Kiểm thử thu thập bình luận thực tế.
- [ ] Tự động thu thập ngày đăng bình luận.
- [ ] Tự động nhận diện ngôn ngữ tiếng Việt.
- [ ] Tối ưu thu thập dữ liệu số lượng lớn.
- [ ] Hoàn thiện bộ dữ liệu nghiên cứu.

## 12. Hướng phát triển

- Mở rộng từ điển từ viết tắt và tiếng lóng.
- Nâng cao độ chính xác khi nhận diện tiếng Việt.
- Tối ưu tốc độ xử lý dữ liệu số lượng lớn.
- Xây dựng chức năng thống kê theo tháng và năm.
- Trực quan hóa dữ liệu bằng biểu đồ.
- Phân tích xu hướng sử dụng từ viết tắt theo thời gian.
- Xây dựng Dashboard phân tích dữ liệu.
- Ứng dụng xử lý ngôn ngữ tự nhiên (NLP).

## 13. Lưu ý và giới hạn

Dự án được xây dựng nhằm phục vụ mục đích học tập, nghiên cứu và phân tích dữ liệu.

Quá trình thu thập dữ liệu cần tuân thủ điều khoản sử dụng của nền tảng TikTok, tôn trọng quyền riêng tư của người dùng và các quy định về bảo vệ dữ liệu cá nhân.

Dự án không thực hiện thu thập thông tin riêng tư hoặc vượt qua các cơ chế bảo vệ của nền tảng.

Khả năng thu thập bình luận phụ thuộc vào dữ liệu được phép truy cập và giao diện TikTok tại thời điểm thực hiện.

Dữ liệu bình luận gốc không được công khai trên Repository này.

## 14. Tác giả

- Tác giả: Nguyễn Thị Tuyết Nhi
- Chuyên ngành: Hệ thống thông tin
- GitHub: [NhiYi](https://github.com/NhiYi)
- Năm thực hiện: 2026

---

TikTok Comment Collector - Vietnamese Text Mining and Data Analysis Project.
