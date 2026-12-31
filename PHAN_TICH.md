# Phân tích và thiết kế: bảng số đo hàm tra cước Viettel

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
| ------------- | ----------------------- | ---------------------------- | --------------------------- |
| Xem bảng số đo | Danh sách các cặp `(n, ms)` | In số thứ tự, kích thước, thời gian và tỉ lệ so với dòng trước | Bảng rỗng thì không có dòng nào để in |
| Thêm số đo | Chuỗi gồm `n` và thời gian (ms) | Thêm một tuple `(n, ms)` vào cuối bảng | `Số đo gồm kích thước và thời gian (ms)`; `Kích thước phải là số nguyên từ 1 đến 100000000`; `Thời gian phải là số lớn hơn 0 và không quá 3600000`; `Kích thước phải gấp đôi dòng trước: cần ...` |
| Kết luận độ phức tạp | Danh sách có ít nhất 3 dòng | In tỉ lệ trung bình và nhóm Big-O tương ứng | `Cần ít nhất 3 dòng số đo` |
| Dự đoán thời gian | Kích thước `n` cần dự đoán (chuỗi số nguyên) | Trả kích thước, số lần gấp đôi và thời gian ước tính | `Cần ít nhất 3 dòng số đo`; `Kích thước dự đoán phải bằng ... nhân 2, 4, 8, ...` |
| Xóa bảng | Không cần dữ liệu nhập | Xóa toàn bộ số đo hiện tại | Không có bẫy dữ liệu |
| Thoát | Lựa chọn `6` | In số dòng hiện có và kết thúc chương trình | Lựa chọn ngoài 1–6: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo bảng bằng `make_rows()` với bốn số đo mẫu.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Nếu chọn xem bảng, duyệt từng dòng và tính tỉ lệ thời gian so với dòng liền trước.
4. Nếu chọn thêm số đo, tách chuỗi nhập thành kích thước và thời gian; kiểm tra kiểu, giới hạn và quy tắc kích thước mới phải gấp đôi dòng cuối. Chỉ dữ liệu hợp lệ mới được thêm.
5. Nếu chọn kết luận, yêu cầu tối thiểu ba dòng, tính các tỉ lệ, lấy trung bình rồi đối chiếu với các mốc 1.5, 3 và 6. Tính thêm độ chênh giữa tỉ lệ lớn nhất và nhỏ nhất; nếu lớn hơn 0.5 thì cảnh báo nên đo lại.
6. Nếu chọn dự đoán, kiểm tra kích thước cần dự đoán bằng kích thước cuối nhân 2, 4, 8, ... Sau đó lấy thời gian cuối nhân với tỉ lệ trung bình lũy thừa số lần gấp đôi.
7. Nếu chọn xóa, làm rỗng bảng. Nếu chọn thoát, in số dòng hiện tại và dừng chương trình. Lỗi dữ liệu được bắt và in ra, menu vẫn tiếp tục.

## 3. Chạy tay dữ liệu mẫu

Tỉ lệ của mỗi dòng được tính bằng thời gian dòng hiện tại chia cho thời gian dòng ngay trước:

| **n** | **Thời gian (ms)** | **Tỉ lệ so với dòng trước** |
| ----- | ------------------ | --------------------------- |
| 1000  | 2.1                | - |
| 2000  | 8.3                | 8.3 / 2.1 = **3.95** |
| 4000  | 33.5               | 33.5 / 8.3 = **4.04** |
| 8000  | 133.0              | 133.0 / 33.5 = **3.97** |

Tỉ lệ trung bình:

`(3.95238 + 4.03614 + 3.97015) / 3 ≈ 3.99`

Kết luận: **O(n²)** vì tỉ lệ trung bình nằm trong khoảng từ 3 đến dưới 6.

Dự đoán 16.000: `133.0 × 3.99 ≈ 530.2 ms` (khoảng **530.2 ms**).

Dự đoán 64.000: `133.0 × 3.99³ ≈ 8.4 giây`.

## 4. Tỉ lệ và nhóm độ phức tạp

Khi kích thước đầu vào tăng gấp đôi, ta so sánh thời gian chạy mới với thời gian chạy trước. Tỉ lệ gần 1 cho thấy thời gian ít thay đổi; tỉ lệ gần 2 thường tương ứng với tăng tuyến tính; tỉ lệ gần 4 thường gợi ý tăng bậc hai; tỉ lệ gần 8 thường gợi ý tăng bậc ba.

| **Tỉ lệ trung bình** | **Nhóm độ phức tạp dự đoán** |
| -------------------- | ---------------------------- |
| Nhỏ hơn 1.5 | O(1) hoặc O(log n) |
| Từ 1.5 đến dưới 3 | O(n) hoặc O(n log n) |
| Từ 3 đến dưới 6 | O(n²) |
| Từ 6 trở lên | O(n³) hoặc lớn hơn |

Đây là kết luận thực nghiệm dựa trên số đo, không phải chứng minh toán học về độ phức tạp của hàm.

## 5. Vì sao số đo dao động và cách giảm

Thời gian đo có thể dao động do máy đang chạy các chương trình khác, CPU thay đổi xung nhịp, dữ liệu đầu vào không giống nhau, bộ nhớ đệm, hệ điều hành hoặc sai số của công cụ đo. Vì vậy, các tỉ lệ liên tiếp không nhất thiết bằng nhau.

Để giảm dao động, nên đo nhiều lần với cùng điều kiện, dùng cùng loại dữ liệu, chạy thử làm nóng chương trình trước khi đo, hạn chế ứng dụng nền và lấy thời gian trung vị hoặc trung bình của nhiều lần chạy. Nếu độ chênh giữa tỉ lệ lớn nhất và nhỏ nhất vượt 0.5, chương trình sẽ cảnh báo nên đo lại.
