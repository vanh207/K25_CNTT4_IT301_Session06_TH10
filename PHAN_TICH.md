# Phân tích và thiết kế: chốt ca KiotViet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không nhập | Mã 4 chữ số, tên, tồn đầu ca | Danh mục rỗng: không có dòng |
| 2. Ghi giao dịch | Mã 4 chữ số; số lượng nguyên dương | Mã giao dịch thứ tự và xác nhận | Mã sai; số lượng 0/âm/thập phân/chữ |
| 3. Chốt ca | Không nhập | Tồn cuối từng mặt hàng và giao dịch bị từ chối | Danh mục rỗng: mọi giao dịch bị từ chối |
| 4. Đo | Không nhập | Bảng thời gian bản cũ/mới | Không có |
| 5. Thoát | Chọn 5 | Lời chào kết thúc | Menu sai |

## 2. Phân tích close_slow

| Nội dung | Kết quả theo n, m | Lý do |
|---|---|---|
| Số lần so sánh mã | Tối đa n lần cho mỗi giao dịch, trường hợp xấu O(nm) | Với mỗi giao dịch, vòng dò danh mục tìm mã |
| Big-O thời gian | O(nm) | Tổng hai vòng danh mục/giao dịch và dò tuyến tính |
| Bộ nhớ phụ | O(n+m) trong trường hợp từ chối và stocks | stocks O(n), rejected O(m) |

## 3. Thiết kế close_fast và số đo

Dựa vào điều gì của mã hàng:

Mã hàng là số nguyên 0–9999. Tạo hai list độ dài 10000: `stocks` chứa tồn theo đúng chỉ số mã, `positions` chứa vị trí trong danh mục theo mã. Dò mã vì vậy thành truy cập trực tiếp.

Phiên bản Python, máy đo:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 9.8 | 0.27 |
| 1.000 | 37.1 | 0.39 |
| 2.000 | 164.4 | 0.53 |

Địa chỉ trực tiếp cho phép chốt ca trong O(n+m), ngoài mảng cố định kích thước 10000. Khi n,giao dịch gấp đôi, bản cũ tăng xấp xỉ 4 lần; bản mới tăng chậm.

## Nghiên cứu mở rộng

Địa chỉ trực tiếp dùng được khi:

Khóa là số nguyên nằm trong miền hữu hạn, nhỏ, liên tục. Ví dụ mã 0000–9999; bỏ qua khoảng không dùng có thể lãng phí.

Mã vạch 13 chữ số cần bao nhiêu bộ nhớ:

Miền khóa `10^13` ô. Với Python, mỗi ô trong list là con trỏ 8 byte: khoảng `10^13 * 8 + 64` byte, tức 80.000.000.000.000 byte (xấp xỉ 80 TB). Script thực tế cho list [-1]*10^4 và [-1]*10^6 lần lượt 80.056 và 8.000.056 byte.

Ý tưởng bảng băm:

Bảng băm ánh xạ mã dài xuống mảng kích thước gần số mặt hàng bằng hàm băm, xử lý va chạm (chaining hoặc open addressing). Truy cập trung bình O(1) và bộ nhớ phụ O(n) thay vì phụ thuộc phạm vi khóa.

Kết quả nghien_cuu.py:

`[-1] * 10^4`: 80.056 byte; `[-1] * 10^6`: 8.000.056 byte. Sáu mã tự chọn không có cặp trùng phần dư khi chia cho 10007.

Nguồn đã đọc:

1. Python Software Foundation, `timeit — Measure execution time of small code snippets`: https://docs.python.org/3/library/timeit.html
2. Python Software Foundation, `sys.getsizeof`: https://docs.python.org/3/library/sys.html#sys.getsizeof
