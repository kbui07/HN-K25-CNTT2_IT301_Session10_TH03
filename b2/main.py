
"""
Chương trình menu dòng lệnh kiểm tra mẫu in Sapo.
Chạy: python main.py
"""

from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính."""

    templates = make_templates()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Xem các mẫu in.
        if choice == "1":
            for index, template in enumerate(templates, start=1):
                print(f"{index}. {template}")

        # Chức năng 2: Thêm mẫu in.
        elif choice == "2":
            text = input("Mẫu in: ")

            try:
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Kiểm tra mẫu in.
        elif choice == "3":
            print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")

            check_choice = input("Chọn cách kiểm tra: ").strip()

            if check_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            text = input("Mẫu in: ")

            try:
                text = clean(text)
                error = check_template(text)

                if check_choice == "1":
                    if error is None:
                        print("Hợp lệ")
                    else:
                        print("Không hợp lệ")
                else:
                    if error is None:
                        print("Hợp lệ")
                    else:
                        print(error)

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Thoát.
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break

        # Nhập sai menu chính.
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
            )


if __name__ == "__main__":
    main()
