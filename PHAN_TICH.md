
# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem mẫu in | Không cần nhập thêm | In danh sách mẫu, mỗi mẫu một dòng và đánh số từ 1 | Nếu danh sách rỗng: in "Chưa có mẫu in nào." |
| 2. Thêm mẫu in | Chuỗi mẫu in | Thêm mẫu vào danh sách và thông báo thành công | Mẫu rỗng hoặc dài hơn 200 ký tự: báo lỗi. Ngoặc sai hoặc nháy kép chưa đóng: báo chi tiết lỗi. Không thêm mẫu sai. |
| 3. Kiểm tra mẫu | Chuỗi mẫu và cách kiểm tra 1 hoặc 2 | Cách 1: in "Hợp lệ" nếu đúng, "Không hợp lệ" nếu sai. Cách 2: in "Hợp lệ" hoặc nội dung lỗi chi tiết. | Mẫu rỗng hoặc dài hơn 200 ký tự: báo lỗi. Menu phụ không phải 1 hoặc 2: báo lỗi lựa chọn. |
| 4. Thoát | Lựa chọn 4 | In thông báo thoát và kết thúc chương trình | Không có. |

### Các trường hợp kiểm tra đặc biệt

- `([)]`: không hợp lệ, lỗi tại vị trí 3 vì dấu `)` không khớp với dấu `[` đang ở đỉnh ngăn xếp.
- `"{" "}"`: hợp lệ vì các dấu ngoặc nằm trong nháy kép được bỏ qua.
- `"abc`: nháy kép chưa đóng, báo vị trí 1.
- `a)(`: báo lỗi tại vị trí 2 vì dấu `)` không có dấu mở trước đó. Không tiếp tục để báo dấu `(`.
- `{[(`: báo dấu `(` chưa đóng tại vị trí 3 vì đây là dấu mở gần cuối nhất.
- Chuỗi rỗng hoặc chuỗi có độ dài lớn hơn 200: không hợp lệ theo quy tắc của hàm `clean`.
- Menu chính và menu phụ nhập lựa chọn ngoài phạm vi: báo lỗi và tiếp tục chương trình.

## 2. Luồng chương trình

### Menu chính

1. Khởi tạo danh sách mẫu bằng `make_templates()`.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1: duyệt danh sách và in từng mẫu.
5. Nếu chọn 2:
   - Nhập mẫu mới.
   - Gọi `add_template()` để chuẩn hóa, kiểm tra và thêm mẫu.
   - Nếu có lỗi, in thông báo lỗi và không thêm mẫu.
6. Nếu chọn 3:
   - Hiển thị menu phụ.
   - Nhận cách kiểm tra 1 hoặc 2.
   - Nhập mẫu cần kiểm tra.
   - Gọi `clean()` và `check_template()`.
   - In kết quả đúng theo cách kiểm tra đã chọn.
7. Nếu chọn 4: kết thúc vòng lặp.
8. Nếu lựa chọn sai: in lỗi và quay lại menu chính.

### Thuật toán check_template

1. Tạo một ngăn xếp rỗng.
2. Duyệt từng ký tự từ trái sang phải, vị trí bắt đầu từ 1.
3. Nếu đang ở trong nháy kép:
   - Gặp dấu `"` thì thoát khỏi trạng thái nháy kép.
   - Các ký tự còn lại bỏ qua.
4. Nếu gặp dấu `"` bên ngoài nháy kép: bật trạng thái nháy kép.
5. Nếu gặp `(`, `[` hoặc `{`: đẩy ký tự và vị trí vào ngăn xếp.
6. Nếu gặp `)`, `]` hoặc `}`:
   - Ngăn xếp rỗng: báo ngoặc đóng không có ngoặc mở.
   - Lấy ngoặc mở trên đỉnh ngăn xếp.
   - Nếu không khớp: báo lỗi kèm vị trí ngoặc mở.
7. Duyệt hết chuỗi:
   - Nếu nháy kép chưa đóng: báo vị trí dấu nháy mở.
   - Nếu ngăn xếp còn phần tử: báo ngoặc mở ở đỉnh ngăn xếp.
   - Nếu không còn lỗi: trả về `None`.

## 3. Chạy tay check_template

### Mẫu: Giảm (10%]

| Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|
| G (1) | Rỗng | Bỏ qua |
| i (2) | Rỗng | Bỏ qua |
| ả (3) | Rỗng | Bỏ qua |
| m (4) | Rỗng | Bỏ qua |
| Khoảng trắng (5) | Rỗng | Bỏ qua |
| ( (6) | `(` | Đẩy vào ngăn xếp |
| 1 (7) | `(` | Bỏ qua |
| 0 (8) | `(` | Bỏ qua |
| % (9) | `(` | Bỏ qua |
| ] (10) | Rỗng sau khi lấy `(` | Lỗi: `]` không khớp với `(` ở vị trí 6 |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

### Mẫu: ([)]

| Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|
| ( (1) | `(` | Đẩy vào ngăn xếp |
| [ (2) | `(`, `[` | Đẩy vào ngăn xếp |
| ) (3) | `(` | Lấy `[` ra, nhưng `)` cần `(` | Lỗi tại vị trí 3 |

Kết quả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`.

## 4. Big-O, bộ nhớ

Gọi n là số ký tự của mẫu in.

- Thời gian: O(n), vì thuật toán duyệt chuỗi tối đa một lần. Mỗi ký tự chỉ thực hiện một số thao tác ngăn xếp có thời gian O(1).
- Bộ nhớ: O(n) trong trường hợp xấu nhất, vì các dấu ngoặc mở có thể được lưu vào ngăn xếp.
- Bộ nhớ ngăn xếp lớn nhất khi chuỗi có nhiều dấu ngoặc mở liên tiếp mà chưa có dấu ngoặc đóng, ví dụ `((((((` hoặc `{{[[(...`.
- Chỉ đếm số lượng ngoặc là không đủ vì không kiểm tra được thứ tự và loại ngoặc. Ví dụ `([)]` có hai ngoặc mở và hai ngoặc đóng nhưng vẫn sai thứ tự.
