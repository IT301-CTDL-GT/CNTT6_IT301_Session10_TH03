"""Menu dòng lệnh quản lý mẫu in Sapo."""

from mau_in import add_template, check_template, clean, is_balanced, make_templates


def show_menu():
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def check_one_template():
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    method = input("Chọn cách kiểm tra: ").strip()
    if method not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    try:
        text = clean(input("Mẫu in: "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    error = check_template(text)
    if method == "1":
        print("Hợp lệ" if error is None else "Không hợp lệ")
    elif error is None:
        print("Hợp lệ")
    else:
        print(error)


def main():
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            for number, template in enumerate(templates, start=1):
                print(f"{number}. {template}")
        elif choice == "2":
            try:
                added = add_template(templates, input("Mẫu in: "))
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã thêm mẫu {len(templates)}.")
        elif choice == "3":
            check_one_template()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            return
        elif not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
