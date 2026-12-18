# PHAN_TICH.md - Phân tích lỗi làm sạch mã khuyến mãi

## 1. Chạy tay kịch bản (mã hiện tại)

| Mã đầu vào | Sau chuẩn hóa | Kết quả mã hiện tại |
|---|---|---|
| XANH50 | XANH50 | XANH50 |
| xanhtet | xanhtet | xanhtet |
| GIAM20 | GIAM20 | GIAM20 |
| "" | "" | "" |
| XANH50 | XANH50 | XANH50 |
| Giam20 | Giam20 | Giam20 |
| SANBAY | SANBAY | SANBAY |
| "   " | "" | "" |

Mã hiện tại chỉ sử dụng `strip()` mà không sử dụng `upper()`, nên mã viết thường vẫn còn.

Ngoài ra, `set()` loại bỏ phần tử trùng nhưng không giữ thứ tự xuất hiện ban đầu và không loại bỏ chuỗi rỗng.

## 2. Thứ tự của set giữa các lần chạy

Chạy chương trình ba lần có thể cho thứ tự các mã khác nhau.

Nguyên nhân là set sử dụng hàm `hash()` để xác định vị trí lưu trữ phần tử. Giá trị hash của chuỗi có thể thay đổi giữa các lần chạy Python do cơ chế hash randomization.

Vì vậy, không thể sử dụng `list(set(...))` nếu cần giữ thứ tự ban đầu.

## 3. Thiết kế set đã gặp + list kết quả (chạy tay)

Sử dụng:
- `seen`: set lưu các mã đã xuất hiện.
- `result`: list lưu kết quả theo đúng thứ tự ban đầu.

| Mã đầu vào | Sau chuẩn hóa | seen | result |
|---|---|---|---|
| XANH50 | XANH50 | {XANH50} | [XANH50] |
| xanhtet | XANHTET | {XANH50, XANHTET} | [XANH50, XANHTET] |
| GIAM20 | GIAM20 | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| "" | "" | Không đổi | Không đổi |
| XANH50 | XANH50 | Không đổi | Không đổi |
| Giam20 | GIAM20 | Không đổi | Không đổi |
| SANBAY | SANBAY | {XANH50, XANHTET, GIAM20, SANBAY} | [XANH50, XANHTET, GIAM20, SANBAY] |
| "   " | "" | Không đổi | Không đổi |

Kết quả cuối cùng:

`['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']`

## 4. Chi phí của new_codes

Trong mã cũ, `code not in old` sử dụng list.

Nếu `old` có m phần tử thì mỗi lần kiểm tra có thể phải duyệt m phần tử, độ phức tạp O(m).

Với n mã mới, toàn bộ hàm có độ phức tạp:

O(n × m)

Cách sửa:
- Chuyển danh sách mã cũ thành set một lần.
- Sử dụng set để kiểm tra mã đã tồn tại.
- Dùng thêm set để tránh mã trùng trong đợt mới.

Độ phức tạp trung bình sau khi sửa:

O(n + m)

## 5. Số đo khi kích thước gấp đôi

Bảng đo thời gian tham khảo, cần chạy thực tế trên máy để ghi số liệu chính xác.

| m = n | Mã cũ | Mã mới | Trước sửa | Sau sửa |
|---|---:|---:|---|---|
| 5.000 | 5.000 | 5.000 | O(n × m) | O(n + m) |
| 10.000 | 10.000 | 10.000 | O(n × m) | O(n + m) |
| 20.000 | 20.000 | 20.000 | O(n × m) | O(n + m) |

Khi kích thước tăng gấp đôi:
- Trước sửa: thời gian lý thuyết tăng khoảng 4 lần.
- Sau sửa: thời gian lý thuyết tăng khoảng 2 lần.

Thời gian thực tế có thể chênh lệch do CPU, bộ nhớ và chi phí xử lý chuỗi.

## 6. Vì sao không sắp xếp?

Không thể sắp xếp kết quả theo bảng chữ cái vì yêu cầu nghiệp vụ là giữ thứ tự xuất hiện lần đầu.

Sắp xếp sẽ thay đổi thứ tự ban đầu của phòng ban gửi lên, khiến mã khuyến mãi chính có thể bị chuyển xuống vị trí khác.

Vì vậy, phải dùng set để kiểm tra trùng và list để lưu thứ tự.

## 7. Bộ nhớ phụ

- `clean_codes`: O(k), với k là số mã duy nhất sau chuẩn hóa.
- `new_codes`: O(m + n), gồm set mã cũ, set mã đã gặp và list kết quả.

Đây là mức bộ nhớ phụ tuyến tính, phù hợp với dữ liệu hàng chục nghìn mã.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Đợt rỗng: `[]` | `[]` | Đạt |
| Chỉ có mã rỗng: `["", "  ", ""]` | `[]` | Đạt |
| Cùng mã viết ba kiểu: `["giam20", "GIAM20", " Giam20 "]` | `["GIAM20"]` | Đạt |
| Mã mới trùng mã cũ khác hoa thường: `existing=["GIAM20"], incoming=["giam20", "XANH50"]` | `["XANH50"]` | Đạt |
| Không có mã mới: `existing=["A", "B"], incoming=["a", "B", " A "]` | `[]` | Đạt |

## Kết luận

Lỗi của chương trình cũ nằm ở việc sử dụng set trực tiếp để tạo list, không chuẩn hóa chữ hoa và sử dụng phép tìm kiếm trên list trong vòng lặp.

Sau khi sửa:
- Chuẩn hóa mã bằng `strip().upper()`.
- Loại bỏ mã rỗng.
- Dùng set để loại bỏ mã trùng.
- Dùng list để giữ thứ tự xuất hiện.
- Chuyển dữ liệu cũ thành set để tăng tốc độ tìm kiếm.

Hai hàm đạt độ phức tạp trung bình O(n + m) đối với đợt dữ liệu lớn.