# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem kho | Không có | Mỗi sản phẩm: `vị trí. mã | tên`; vị trí bắt đầu từ 0 | Kho rỗng thì không có dòng sản phẩm |
| Tra mã | Chuỗi mã sản phẩm | `Tìm thấy mã | tên ở vị trí i (k lần xét)` hoặc `Không có mã (k lần xét)` | Mã sai: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`; kho rỗng trả không có với 0 lần xét; mã không tồn tại không gây lỗi |
| Thêm sản phẩm | Mã và tên (chuỗi) | `Đã thêm mã ở vị trí i` | Mã sai như `PNJ10`: báo định dạng; mã trùng như `PNJ1008`: `Lỗi: Mã sản phẩm đã có: PNJ1008`; tên rỗng/toàn khoảng trắng hoặc dài hơn 30 ký tự: `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự`; không thay đổi kho khi lỗi |
| Thoát | Không có | `Kho có n sản phẩm. Tạm biệt!` | — |
| Chọn menu | Chuỗi nhập | Thực hiện lựa chọn 1–4 | Giá trị khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

Khởi tạo danh sách đã sắp xếp bằng `make_stock()`, sau đó lặp menu. Lựa chọn 1 in từng phần tử kèm chỉ số. Lựa chọn 2 chuẩn hóa và kiểm tra mã, tìm nhị phân rồi in tên/vị trí/số lần xét hoặc thông báo không có. Lựa chọn 3 kiểm tra mã và tên, tìm vị trí chèn nhị phân rồi chèn để giữ thứ tự. Lựa chọn 4 in số lượng và kết thúc. Lỗi dữ liệu được bắt tại menu và in với tiền tố `Lỗi: `; vòng lặp tiếp tục.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

Chuẩn hóa mã bằng cách bỏ khoảng trắng hai đầu và viết hoa; mã hợp lệ có đúng dạng `PNJ` theo sau bởi 4 chữ số. Đặt `lo = 0`, `hi = n - 1`, `checks = 0`. Khi `lo <= hi`, tính `mid = (lo + hi) // 2`, tăng `checks` vì vừa xét `items[mid]`. Nếu mã tại giữa bằng mã cần tìm thì trả `(mid, checks)`. Nếu nhỏ hơn thì tìm nửa phải bằng `lo = mid + 1`; nếu lớn hơn thì tìm nửa trái bằng `hi = mid - 1`. Khi đoạn tìm kiếm rỗng, trả `(None, checks)`.

Lưu đồ dạng chữ: Bắt đầu → thiết lập `lo`, `hi` → còn `lo <= hi`? Nếu không: trả không tìm thấy. Nếu có: tính `mid`, xét mã → bằng: trả vị trí; nhỏ hơn: tăng `lo`; lớn hơn: giảm `hi` → quay lại kiểm tra điều kiện.

Chạy tay trên kho mẫu (các khoảng là chỉ số đóng):

| Mã tra | Bước | `lo` | `hi` | `mid` | Mã tại giữa / kết quả |
|---|---:|---:|---:|---:|---|
| PNJ1003 | 1 | 0 | 6 | 3 | PNJ1017 > PNJ1003, `hi = 2` |
| | 2 | 0 | 2 | 1 | PNJ1008 > PNJ1003, `hi = 0` |
| | 3 | 0 | 0 | 0 | PNJ1003: tìm thấy vị trí 0 |
| PNJ1030 | 1 | 0 | 6 | 3 | PNJ1017 < PNJ1030, `lo = 4` |
| | 2 | 4 | 6 | 5 | PNJ1026 < PNJ1030, `lo = 6` |
| | 3 | 6 | 6 | 6 | PNJ1030: tìm thấy vị trí 6 |
| PNJ1020 | 1 | 0 | 6 | 3 | PNJ1017 < PNJ1020, `lo = 4` |
| | 2 | 4 | 6 | 5 | PNJ1026 > PNJ1020, `hi = 4` |
| | 3 | 4 | 4 | 4 | PNJ1021 > PNJ1020, `hi = 3`; đoạn rỗng |

Vị trí chèn cũng dùng tìm kiếm nhị phân, trên khoảng nửa mở `[lo, hi)`: nếu mã giữa nhỏ hơn mã mới thì dịch `lo` sang phải, còn lại dịch `hi` về `mid`. Kết quả `lo` là vị trí chèn đầu tiên phù hợp.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

Trong tìm kiếm trên đoạn đóng `[lo, hi]`, khi chỉ còn một phần tử thì `lo == hi` và phần tử đó vẫn phải được xét. Dùng `lo < hi` sẽ bỏ qua trường hợp này, nên có thể bỏ sót mã đầu hoặc mã cuối. Mỗi vòng lặp loại bỏ `mid` cùng một nửa đoạn còn lại: hoặc `lo` tăng ít nhất 1, hoặc `hi` giảm ít nhất 1. Vì đoạn hữu hạn và không thể tăng `lo`/giảm `hi` vô hạn, cuối cùng `lo > hi` và vòng lặp dừng. Với danh sách rỗng, ban đầu `hi = -1`, nên không có lần xét nào.

## 5. Số lần xét nhiều nhất và Big-O

Mỗi lần xét, độ dài đoạn còn lại giảm xấp xỉ một nửa. Số lần xét tối đa là `floor(log2(n)) + 1` với `n > 0` (và 0 khi `n = 0`), tương đương `O(log n)`; với 9.000 mã tối đa 14 lần. Tìm vị trí chèn cũng mất `O(log n)`. Tuy nhiên chèn vào list có thể phải dời tối đa `n` phần tử, nên phần chèn là `O(n)` và tổng thao tác thêm là `O(n)`; bộ nhớ phụ trợ tìm kiếm là `O(1)`.
