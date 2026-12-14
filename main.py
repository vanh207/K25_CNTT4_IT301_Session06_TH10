"""Chương trình menu dòng lệnh chốt ca KiotViet. Chạy: python main.py"""
from chot_ca import make_catalog, make_sales, close_fast, add_sale, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== KIOTVIET - CHỐT CA BÁN HÀNG =====")
    print("1. Xem danh mục đầu ca")
    print("2. Ghi giao dịch bán")
    print("3. Chốt ca")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    sales = make_sales()
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-5): ").strip()
        print()
        if choice == "1":
            for item in catalog:
                print(str(item[0]).zfill(4) + " | " + item[1] + " | tồn " + str(item[2]))
        elif choice == "2":
            code_text = input("Mã hàng: ")
            quantity_text = input("Số lượng: ")
            try:
                code, quantity = add_sale(sales, code_text, quantity_text)
                print("Đã ghi giao dịch " + str(len(sales)) + ": " + str(code).zfill(4) + " x " + str(quantity) + ".")
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            stocks, rejected = close_fast(catalog, sales)
            for i in range(len(catalog)):
                print(str(catalog[i][0]).zfill(4) + " | " + catalog[i][1] + " | còn " + str(stocks[i]))
            if rejected:
                print("Giao dịch bị từ chối: " + ", ".join(str(k) for k in rejected))
            else:
                print("Giao dịch bị từ chối: không có")
        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, old_ms, new_ms in benchmark(SIZES, number=1):
                print(str(n) + " | " + ("%.1f" % old_ms) + " | " + ("%.1f" % new_ms))
        elif choice == "5":
            print("Đã chốt sổ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print("\n[menu chính]")


if __name__ == "__main__":
    main()
