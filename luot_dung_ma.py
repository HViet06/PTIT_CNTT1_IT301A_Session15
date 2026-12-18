
"""Sổ lượt dùng mã khuyến mãi Xanh SM."""


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, chữ in hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        self.codes = {}
        self.used = set()

    def add_code(self, code, max_uses):
        code = normalize(code)

        if max_uses < 1:
            return f"Số lượt không hợp lệ: {max_uses}"

        if code in self.codes:
            return f"Mã đã tồn tại: {code}"

        self.codes[code] = max_uses
        return f"Đã thêm mã {code} ({max_uses} lượt)"

    def use(self, customer, code):
        customer = normalize(customer)
        code = normalize(code)

        if code not in self.codes:
            return f"Mã không tồn tại: {code}"

        key = (customer, code)

        if key in self.used:
            return f"{customer} đã dùng mã {code}"

        if self.codes[code] <= 0:
            return f"Mã {code} đã hết lượt"

        # Chỉ cập nhật dữ liệu khi yêu cầu hợp lệ.
        self.codes[code] -= 1
        self.used.add(key)

        return f"Áp dụng {code} cho {customer} (còn {self.codes[code]} lượt)"

    def remaining(self, code):
        code = normalize(code)
        return self.codes.get(code, -1)


if __name__ == "__main__":
    book = PromoBook()

    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))
    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))
    print("Còn lại:", book.remaining("XANH50"), book.remaining("TET2026"))
