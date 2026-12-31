"""Chương trình menu dòng lệnh phân tích bảng số đo của Viettel. Chạy: python main.py"""

from bang_do import (
    make_rows, show_time, add_measure, ratios, average_ratio,
    guess, spread, predict
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL - BẢNG SỐ ĐO HÀM TRA CƯỚC =====")
    print("1. Xem bảng số đo")
    print("2. Thêm số đo")
    print("3. Kết luận độ phức tạp")
    print("4. Dự đoán thời gian")
    print("5. Xóa bảng để đo hàm khác")
    print("6. Thoát")


def show_rows(rows):
    """In từng dòng số đo và tỉ lệ so với dòng ngay trước."""
    values = ratios(rows)
    for index, (n, ms) in enumerate(rows):
        if index == 0:
            ratio_text = "-"
        else:
            ratio_text = "%.2f" % values[index - 1]
        print("%d. n = %d | %.1f ms | tỉ lệ %s" %
              (index + 1, n, ms, ratio_text))


def conclusion_menu(rows):
    """In số dòng, tỉ lệ trung bình, kết luận và cảnh báo độ dao động."""
    print("Có %d dòng số đo" % len(rows))
    ratio = average_ratio(rows)
    print("Tỉ lệ trung bình %.2f: %s" % (ratio, guess(ratio)))

    difference = spread(rows)
    if difference > 0.5:
        print("Cảnh báo: các tỉ lệ chênh nhau %.2f, nên đo lại" % difference)


def add_menu(rows):
    """Nhập và thêm một số đo."""
    measure_text = input("Nhập n và thời gian (ms): ")
    row = add_measure(rows, measure_text)
    print("Đã thêm dòng %d: n = %d, %.1f ms" %
          (len(rows), row[0], row[1]))


def predict_menu(rows):
    """Nhập kích thước cần dự đoán và in thời gian ước tính."""
    size_text = input("Nhập kích thước n cần dự đoán: ")
    size, doubles, ms = predict(rows, size_text)
    ratio = average_ratio(rows)
    print("Dự đoán n = %d: %s (tỉ lệ trung bình %.2f, gấp đôi %d lần)" %
          (size, show_time(ms), ratio, doubles))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    rows = make_rows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            match choice:
                case "1":
                    show_rows(rows)

                case "2":
                    add_menu(rows)

                case "3":
                    conclusion_menu(rows)

                case "4":
                    predict_menu(rows)

                case "5":
                    rows.clear()
                    print("Đã xóa bảng số đo")

                case "6":
                    print("Bảng có %d dòng số đo. Tạm biệt!" % len(rows))
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
