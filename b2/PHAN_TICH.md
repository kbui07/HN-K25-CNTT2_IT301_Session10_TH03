
# PHÂN TÍCH VÀ THIẾT KẾ: MẪU IN SAPO

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem mẫu in | Không có | Hiển thị danh sách mẫu in | Không có mẫu thì danh sách trống |
| 2. Thêm mẫu in | Chuỗi ký tự | Thêm mẫu vào danh sách | Mẫu trống, dài hơn 200 ký tự hoặc sai ngoặc |
| 3. Kiểm tra mẫu | Chuỗi mẫu và cách kiểm tra | Hợp lệ | Không hợp lệ hoặc thông báo chi tiết vị trí |
| 4. Thoát | Lựa chọn 4 | Thông báo kết thúc chương trình | Không có |

### Các trường hợp đặc biệt

- Ngoặc đóng không có ngoặc mở: báo vị trí ngoặc đóng.
- Ngoặc đóng không khớp: báo vị trí ngoặc đóng và vị trí ngoặc mở.
- Nháy kép chưa đóng: báo vị trí dấu nháy kép mở.
- Ngoặc mở chưa đóng: báo vị trí ngoặc mở gần cuối nhất.
- Ngoặc nằm trong nháy kép: không được tính.
- Mẫu rỗng hoặc dài hơn 200 ký tự: báo lỗi dữ liệu.
- Nhập sai menu chính hoặc menu phụ: thông báo lựa chọn không hợp lệ.

## 2. Luồng chương trình

### Bước 1: Khởi tạo

- Gọi make_templates() để lấy các mẫu in có sẵn.
- Khởi tạo LinkedStack khi cần kiểm tra mẫu.

### Bước 2: Hiển thị menu

Người dùng chọn một trong bốn chức năng.

### Bước 3: Xử lý chức năng

- Chọn 1: Hiển thị toàn bộ mẫu in.
- Chọn 2: Nhập mẫu, làm sạch dữ liệu, kiểm tra ngoặc. Nếu hợp lệ thì thêm vào danh sách.
- Chọn 3: Hiển thị menu phụ, nhập mẫu và kiểm tra theo cách đã chọn.
- Chọn 4: Kết thúc chương trình.

### Bước 4: Xử lý lỗi

Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi và quay lại menu chính.

### Mã giả check_template

1. Tạo ngăn xếp rỗng.
2. Đặt trạng thái nháy kép là False.
3. Duyệt từng ký tự từ trái sang phải.
4. Nếu gặp dấu nháy kép:
   - Đổi trạng thái nháy kép.
   - Lưu vị trí dấu nháy mở nếu cần.
5. Nếu đang ở trong nháy kép thì bỏ qua ký tự.
6. Nếu gặp ngoặc mở thì push vào ngăn xếp.
7. Nếu gặp ngoặc đóng:
   - Nếu ngăn xếp rỗng thì báo lỗi không có dấu mở.
   - Nếu sai loại ngoặc thì báo lỗi không khớp.
   - Nếu đúng thì pop khỏi ngăn xếp.
8. Kết thúc chuỗi:
   - Nếu còn nháy kép mở thì báo lỗi nháy kép.
   - Nếu còn ngoặc mở thì báo ngoặc mở gần cuối nhất.
   - Nếu không còn lỗi thì trả về None.

## 3. Chạy tay check_template

### Trường hợp 1: Mẫu "Giảm (10%]"

| Ký tự | Vị trí | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| G | 1 | Rỗng | Tiếp tục |
| i | 2 | Rỗng | Tiếp tục |
| ả | 3 | Rỗng | Tiếp tục |
| m | 4 | Rỗng | Tiếp tục |
| ( | 6 | ( | Push |
| 1 | 7 | ( | Tiếp tục |
| 0 | 8 | ( | Tiếp tục |
| % | 9 | ( | Tiếp tục |
| ] | 10 | ( | Lỗi không khớp |

Kết quả:

Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6.

### Trường hợp 2: Mẫu "([)]"

| Ký tự | Vị trí | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| ( | 1 | ( | Push |
| [ | 2 | ( [ | Push |
| ) | 3 | ( [ | Lỗi không khớp |
| ] | 4 | Không xét | Dừng tại lỗi đầu tiên |

Kết quả:

Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2.

### Các trường hợp kiểm tra khác

- `"{" "}"`: Hợp lệ vì ngoặc nằm trong nháy kép.
- `a)(`: Lỗi tại vị trí 2 vì dấu ')' không có dấu mở.
- `{[(`: Lỗi tại vị trí 3 vì dấu '(' chưa được đóng.

## 4. Big-O, bộ nhớ

### Độ phức tạp

Gọi n là độ dài mẫu in.

| Phương thức | Chức năng | Big-O |
|---|---|---|
| push | Thêm phần tử vào đỉnh | O(1) |
| pop | Lấy phần tử ở đỉnh | O(1) |
| peek | Xem phần tử ở đỉnh | O(1) |
| is_empty | Kiểm tra ngăn xếp rỗng | O(1) |
| size | Lấy số phần tử | O(1) |
| check_template | Kiểm tra toàn bộ mẫu | O(n) |

### Vì sao chỉ đếm số ngoặc là không đủ?

Cách đếm chỉ biết số lượng ngoặc mở và đóng, không kiểm tra được thứ tự đóng ngoặc.

Ví dụ: ([)]

Số ngoặc mở và đóng bằng nhau nhưng thứ tự không đúng.

LinkedStack giúp kiểm tra ngoặc mở gần nhất có khớp với ngoặc đóng hiện tại hay không.

### Bộ nhớ ngăn xếp

- Bộ nhớ phụ thuộc vào số lượng ngoặc mở chưa được đóng.
- Trường hợp nhiều nhất là mẫu chứa toàn ngoặc mở.
- Với n ký tự, bộ nhớ tối đa là O(n).
- Thời gian kiểm tra toàn bộ mẫu là O(n).
