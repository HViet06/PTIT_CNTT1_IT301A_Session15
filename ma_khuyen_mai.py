"""Làm sạch danh sách mã khuyến mãi Xanh SM trước khi nạp lên hệ thống."""


def clean_codes(codes):
    result = []
    seen = set()

    for code in codes:
        code = code.strip().upper()

        if code and code not in seen:
            seen.add(code)
            result.append(code)

    return result


def new_codes(existing, incoming):
    old = set(clean_codes(existing))
    new = []
    seen = set()

    for code in incoming:
        code = code.strip().upper()

        if code and code not in old and code not in seen:
            seen.add(code)
            new.append(code)

    return new


if __name__ == "__main__":
    batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]

    print("Sau khi làm sạch:", clean_codes(batch))
    print("Mã mới:", new_codes(
        ["GIAM20", "sanbay"],
        ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]
    ))

    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]

    print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")