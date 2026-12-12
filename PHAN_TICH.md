# Phân tích: Sapo Print Template CLI

## Dữ liệu và quy tắc

Mẫu là chuỗi dài từ 1 đến 200 ký tự sau khi bỏ khoảng trắng ở hai đầu. Ba cặp ngoặc hợp lệ là `()`, `[]` và `{}`. Hai dấu nháy kép mở và đóng vùng chữ nguyên văn; mọi dấu ngoặc bên trong vùng này được bỏ qua. Vị trí trong thông báo bắt đầu từ 1 và tính trên chuỗi đã làm sạch.

## Input và output theo chức năng

| Chức năng | Input | Output |
|---|---|---|
| Xem mẫu | Không có | In từng mẫu theo thứ tự, đánh số từ 1. |
| Thêm mẫu | Chuỗi mẫu | Nếu dài 1–200 ký tự và ngoặc/nháy hợp lệ, lưu mẫu đã bỏ khoảng trắng hai đầu và báo số thứ tự. Nếu không, in lỗi, không thêm. |
| Kiểm tra mẫu | Cách kiểm tra (đúng/sai hoặc chi tiết) và chuỗi mẫu | In `Hợp lệ`/`Không hợp lệ`, hoặc `Hợp lệ`/thông báo lỗi đầu tiên. Chuỗi nhập trống hay quá dài được báo là lỗi dữ liệu. |
| Thoát | Lựa chọn 4 | Báo đã lưu mẫu và kết thúc chương trình. |

Lựa chọn menu không phải số hoặc nằm ngoài phạm vi được báo lỗi; vòng lặp vẫn tiếp tục. Mẫu kiểm tra không làm thay đổi danh sách mẫu.

## Trường hợp thường và các bẫy

- Mẫu có cặp ngoặc đúng thứ tự, chẳng hạn `{ten_khach}`: hợp lệ; thêm vào danh sách nếu được chọn chức năng thêm.
- `([)]`: có cùng số ngoặc mở/đóng nhưng sai thứ tự lồng nhau. Dấu `)` tại vị trí 3 là lỗi đầu tiên, vì dấu mở gần nhất là `[` tại vị trí 2.
- `"{" "}"`: hợp lệ. Các ngoặc nằm trong hai đoạn nháy kép đều là chữ nguyên văn.
- `"Lời cảm ơn` (dấu nháy mở tại vị trí 1): khi hết chuỗi, báo vị trí dấu nháy chưa đóng. Ngoặc mở còn lại sau dấu nháy không được báo trước lỗi nháy.
- `a)(`: gặp `)` tại vị trí 2 mà chưa có dấu mở, nên báo lỗi đó ngay; không tiếp tục để báo `(` chưa đóng.
- `{[(`: cuối chuỗi còn nhiều dấu mở; báo dấu `(` ở vị trí 3 vì đây là dấu mở gần cuối nhất.
- Chuỗi rỗng, chỉ có khoảng trắng hoặc dài 201 ký tự: `clean` báo `Mẫu in phải có từ 1 đến 200 ký tự`; danh sách không bị thay đổi.
- Chọn sai ở menu phụ hoặc menu chính: báo lỗi lựa chọn và quay lại menu chính, không thoát chương trình.

## Luồng xử lý

```text
Khởi tạo ba mẫu mặc định
Lặp:
    In menu và đọc lựa chọn
    Nếu xem: in lần lượt các mẫu
    Nếu thêm: làm sạch -> kiểm tra -> thêm khi hợp lệ; nếu sai thì báo lỗi
    Nếu kiểm tra:
        đọc chế độ và mẫu; làm sạch mẫu
        gọi check_template
        in đúng/sai hoặc thông báo lỗi cụ thể
    Nếu thoát: in lời chào kết thúc và dừng
    Nếu lựa chọn sai: báo lỗi và tiếp tục vòng lặp
```

`check_template` duyệt chuỗi từ trái sang phải. Gặp dấu mở thì đưa cặp (dấu, vị trí) vào `LinkedStack`; gặp dấu đóng thì lấy dấu trên đỉnh để đối chiếu. Khi đang ở trong dấu nháy kép, bỏ qua ngoặc. Lỗi đóng không có mở hoặc không khớp được trả về ngay tại vị trí phát hiện.

## Chạy tay ngăn xếp

Đỉnh ngăn xếp ở bên phải trong các biểu diễn dưới đây. Mỗi mục chứa dấu mở và vị trí của nó.

### `Giảm (10%]`

| Ký tự (vị trí) | Nội dung ngăn xếp sau ký tự | Kết quả |
|---|---|---|
| `(` (6) | [`(`@6] | Đẩy dấu mở |
| `]` (10) | [] | Lấy `(`@6 ra; không khớp với `]`, dừng ngay |

Thông báo: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

### `([)]`

| Ký tự (vị trí) | Nội dung ngăn xếp sau ký tự | Kết quả |
|---|---|---|
| `(` (1) | [`(`@1] | Đẩy dấu mở |
| `[` (2) | [`(`@1, `[`@2] | Đẩy dấu mở |
| `)` (3) | [`(`@1] | Lấy `[`@2 ra; không khớp với `)`, dừng ngay |

Thông báo: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`.

## Vì sao cần ngăn xếp và độ phức tạp

Chỉ đếm số ngoặc mở và đóng không lưu thứ tự lồng nhau. Vì vậy, `([)]` có số lượng từng loại đóng/mở cân bằng nhưng vẫn ghép sai cặp. Ngăn xếp luôn đối chiếu dấu đóng với dấu mở gần nhất chưa được ghép.

Với mẫu dài `n`, thời gian kiểm tra là **O(n)**, vì mỗi ký tự được xét tối đa một lần và mỗi ngoặc được đẩy/lấy tối đa một lần. Bộ nhớ phụ là **O(n)** trong trường hợp xấu nhất. Ngăn xếp lớn nhất khi chuỗi mở nhiều ngoặc liên tiếp mà chưa đóng, chẳng hạn `((((...`.
