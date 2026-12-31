"""Bảng số đo thời gian của hàm tra cước Viettel: tính tỉ lệ khi kích thước gấp đôi,
kết luận độ phức tạp và dự đoán thời gian."""


def make_rows():
    """Có sẵn. Số đo ban đầu: list (số thuê bao n, thời gian ms), n gấp đôi dần."""
    return [(1000, 2.1), (2000, 8.3), (4000, 33.5), (8000, 133.0)]


def show_time(ms):
    """850.0 -> "850.0 ms"; 8500.0 -> "8.5 giây"; 150000.0 -> "2.5 phút"."""
    if ms < 1000:
        return "%.1f ms" % ms
    if ms < 60000:
        return "%.1f giây" % (ms / 1000)
    return "%.1f phút" % (ms / 60000)


def parse_measure(text):
    """Đọc chuỗi gồm kích thước n và thời gian ms; hỗ trợ dấu phẩy thập phân."""
    parts = text.strip().split()
    if len(parts) != 2:
        raise ValueError("Số đo gồm kích thước và thời gian (ms)")

    raw_n, raw_ms = parts

    try:
        n = int(raw_n)
    except (ValueError, TypeError):
        raise ValueError("Kích thước phải là số nguyên từ 1 đến 100000000")

    if n < 1 or n > 100000000:
        raise ValueError("Kích thước phải là số nguyên từ 1 đến 100000000")

    try:
        ms = float(raw_ms.replace(",", "."))
    except (ValueError, TypeError):
        raise ValueError("Thời gian phải là số lớn hơn 0 và không quá 3600000")

    if not (0 < ms <= 3600000):
        raise ValueError("Thời gian phải là số lớn hơn 0 và không quá 3600000")

    return n, ms


def add_measure(rows, text):
    """Thêm một dòng số đo vào cuối rows; nếu có dữ liệu thì n mới phải gấp đôi dòng cuối."""
    n, ms = parse_measure(text)

    if rows:
        required_n = rows[-1][0] * 2
        if n != required_n:
            raise ValueError(
                "Kích thước phải gấp đôi dòng trước: cần %d" % required_n
            )

    row = (n, ms)
    rows.append(row)
    return row


def ratios(rows):
    """Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước."""
    result = []
    for index in range(1, len(rows)):
        result.append(rows[index][1] / rows[index - 1][1])
    return result


def average_ratio(rows):
    """Trung bình cộng các tỉ lệ; bảng dưới 3 dòng thì báo lỗi."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")

    values = ratios(rows)
    return sum(values) / len(values)


def guess(ratio):
    """Kết luận độ phức tạp dựa trên tỉ lệ thời gian khi n tăng gấp đôi."""
    if ratio < 1.5:
        return "O(1) hoặc O(log n)"
    if ratio < 3:
        return "O(n) hoặc O(n log n)"
    if ratio < 6:
        return "O(n²)"
    return "O(n³) hoặc lớn hơn"


def spread(rows):
    """Độ chênh giữa tỉ lệ lớn nhất và nhỏ nhất; cần ít nhất 3 dòng."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")

    values = ratios(rows)
    return max(values) - min(values)


def predict(rows, text):
    """Dự đoán thời gian ở n cuối nhân 2, 4, 8, ... theo tỉ lệ trung bình."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")

    try:
        n = int(text.strip())
    except (ValueError, TypeError, AttributeError):
        raise ValueError(
            "Kích thước dự đoán phải bằng %d nhân 2, 4, 8, ..." % rows[-1][0]
        )

    last_n, last_ms = rows[-1]
    multiplier = n / last_n

    # Chỉ chấp nhận bội số nguyên 2, 4, 8, ... của kích thước cuối.
    if n <= 0 or n % last_n != 0:
        raise ValueError(
            "Kích thước dự đoán phải bằng %d nhân 2, 4, 8, ..." % last_n
        )

    factor = n // last_n
    doubles = 0
    while factor > 1 and factor % 2 == 0:
        factor //= 2
        doubles += 1

    if factor != 1 or doubles < 1:
        raise ValueError(
            "Kích thước dự đoán phải bằng %d nhân 2, 4, 8, ..." % last_n
        )

    ratio = average_ratio(rows)
    estimated_ms = last_ms * (ratio ** doubles)
    return n, doubles, estimated_ms
