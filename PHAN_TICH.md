# PHAN_TICH.md - Phân tích và thiết kế lượt dùng mã khuyến mãi

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize` | `text: str` | Chuỗi đã bỏ khoảng trắng và viết hoa | Không có |
| `add_code` | `code: str`, `max_uses: int` | Thông báo thêm mã thành công | Mã tồn tại hoặc số lượt nhỏ hơn 1 |
| `use` | `customer: str`, `code: str` | Thông báo áp dụng thành công, kèm lượt còn lại | Mã không tồn tại, khách đã dùng hoặc mã hết lượt |
| `remaining` | `code: str` | Số lượt còn lại (`int`) | Trả `-1` nếu mã không tồn tại |

Các thông báo lỗi của `use` được kiểm tra theo thứ tự:
1. Mã không tồn tại.
2. Khách đã sử dụng mã.
3. Mã đã hết lượt.

## 2. Chạy tay use của kịch bản

Ban đầu mã XANH50 có 2 lượt.

| Lệnh | Lượt còn lại XANH50 | Các cặp (khách, mã) đã dùng | Thông báo |
|---|---:|---|---|
| KH001 dùng XANH50 | 1 | {(KH001, XANH50)} | Áp dụng XANH50 cho KH001 (còn 1 lượt) |
| KH001 dùng xanh50 | 1 | {(KH001, XANH50)} | KH001 đã dùng mã XANH50 |
| KH002 dùng XANH50 | 0 | {(KH001, XANH50), (KH002, XANH50)} | Áp dụng XANH50 cho KH002 (còn 0 lượt) |
| KH003 dùng XANH50 | 0 | Không đổi | Mã XANH50 đã hết lượt |
| KH003 dùng TET2026 | 0 | Không đổi | Mã không tồn tại: TET2026 |

Lưu ý: Kịch bản chạy thử được cung cấp thực tế có 5 lệnh `use`, không phải 6 lệnh.

## 3. Thiết kế dữ liệu, khóa tuple

Sử dụng hai cấu trúc dữ liệu:

**Dictionary `codes`:**
- Key: mã khuyến mãi.
- Value: số lượt còn lại.
- Ví dụ: `{"XANH50": 2000, "TET2026": 500}`.

Dictionary giúp tra cứu và cập nhật số lượt trong O(1) trung bình.

**Set `used`:**
- Lưu các tuple `(customer, code)`.
- Ví dụ: `{("KH001", "XANH50"), ("KH002", "XANH50")}`.

Set giúp kiểm tra khách đã dùng mã hay chưa trong O(1) trung bình.

Sử dụng tuple vì cần kết hợp mã khách hàng và mã khuyến mãi thành một khóa duy nhất. Tuple có thể hash được khi các phần tử bên trong là chuỗi, nên có thể lưu trong set.

Không chỉ lưu mã khách hàng vì một khách có thể sử dụng nhiều mã khuyến mãi khác nhau.

## 4. Thứ tự kiểm tra

Trong hàm `use`, thứ tự kiểm tra ảnh hưởng trực tiếp đến thông báo trả về.

Ví dụ:
- Mã A có 1 lượt.
- KH001 sử dụng mã A thành công, khiến mã hết lượt.
- KH001 tiếp tục sử dụng mã A.

Nếu kiểm tra khách đã dùng trước, kết quả là:

`KH001 đã dùng mã A`

Nếu kiểm tra hết lượt trước, kết quả là:

`Mã A đã hết lượt`

Theo đặc tả, phải ưu tiên thông báo khách đã dùng mã.

Do đó thứ tự chính xác là:
1. Kiểm tra mã tồn tại.
2. Kiểm tra tuple `(customer, code)` trong set.
3. Kiểm tra số lượt còn lại.
4. Nếu hợp lệ, trừ lượt và thêm tuple vào set.

Các yêu cầu bị từ chối không được thay đổi dữ liệu.

## 5. Chi phí nếu dùng list

Nếu lưu khách đã dùng bằng list cho từng mã, phép kiểm tra `customer in list` có độ phức tạp O(n).

Với 60.000 khách đã sử dụng thành công, riêng quá trình kiểm tra để thêm lần lượt 60.000 khách cần:

0 + 1 + 2 + ... + 59.999

= 1.799.970.000 phép so sánh.

Trong kịch bản 100.000 yêu cầu của đề bài, nếu tiếp tục dùng list và kiểm tra khách trước khi kiểm tra hết lượt, tổng số phép so sánh có thể lên khoảng 3,2 tỷ.

Đây là nguyên nhân khiến chương trình chạy chậm.

Sử dụng set giúp giảm phép kiểm tra xuống O(1) trung bình.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Thêm XANH50 với 2 lượt | Đã thêm mã XANH50 (2 lượt) | Đạt |
| Thêm lại xanh50 với 9 lượt | Mã đã tồn tại: XANH50; lượt vẫn là 2 | Đạt |
| Thêm SANBAY với 0 lượt | Số lượt không hợp lệ: 0 | Đạt |
| KH001 dùng XANH50 hai lần | Lần đầu thành công, lần hai báo đã dùng; còn 1 lượt | Đạt |
| Mã A có 1 lượt, KH001 dùng rồi KH002 dùng | KH002 nhận thông báo hết lượt; còn 0 | Đạt |
| KH001 dùng mã C chưa tồn tại | Mã không tồn tại: C | Đạt |
| KH001 dùng A rồi dùng B | Cả hai lần đều thành công | Đạt |
| KH001 dùng lại A sau khi A hết lượt | KH001 đã dùng mã A | Đạt |
| 100.000 yêu cầu, 60.000 lượt | Có đúng 60.000 lần thành công, còn 0 lượt | Đạt |

## 7. Kịch bản riêng: ba khách dùng chung mã

Tạo mã TET với 2 lượt.

Thực hiện lần lượt:

| Lệnh | Kết quả dự đoán |
|---|---|
| KH001 dùng TET | Áp dụng TET cho KH001 (còn 1 lượt) |
| KH002 dùng TET | Áp dụng TET cho KH002 (còn 0 lượt) |
| KH001 dùng TET lần nữa | KH001 đã dùng mã TET |
| KH003 dùng TET | Mã TET đã hết lượt |

Kết quả dự đoán khớp với quy tắc kiểm tra trong hàm `use`.

Sau khi chạy chương trình, đối chiếu từng thông báo thực tế với bảng trên.

## 8. Độ phức tạp

Gọi:
- m là số mã khuyến mãi.
- u là số cặp khách hàng và mã đã sử dụng.
- L là độ dài chuỗi đầu vào.

| Hàm / phương thức | Thời gian trung bình | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `normalize` | O(L) | O(L) | Tạo chuỗi đã chuẩn hóa |
| `__init__` | O(1) | O(1) | Khởi tạo dict và set rỗng |
| `add_code` | O(L) | O(1) ngoài chuỗi chuẩn hóa | Tra cứu dict và thêm mã |
| `use` | O(L) | O(1) mỗi lần gọi | Tra cứu dict, set và cập nhật dữ liệu |
| `remaining` | O(L) | O(1) ngoài chuỗi chuẩn hóa | Tra cứu dict |
 
Tổng bộ nhớ lưu trữ:
- Dictionary: O(m).
- Set: O(u).

Tổng bộ nhớ phụ của đối tượng PromoBook là O(m + u).

## Kết luận

Giải pháp sử dụng Dictionary để quản lý số lượt và Set để lưu các cặp khách hàng – mã khuyến mãi.

Các thao tác kiểm tra, thêm và cập nhật đều có độ phức tạp O(1) trung bình, không phải duyệt tuần tự danh sách.

Hàm `use` chỉ cập nhật số lượt và lịch sử sử dụng khi yêu cầu hợp lệ. Nhờ đó chương trình không bị trừ lượt sai, không cho khách sử dụng lại cùng mã và đáp ứng được yêu cầu xử lý 100.000 lượt trong 2 giây.