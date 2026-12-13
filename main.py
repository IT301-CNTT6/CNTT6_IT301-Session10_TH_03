
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    templates = make_templates()

    while True:
        show_menu()

        choice = input("Nhập lựa chọn: ")

        try:
            if choice == "1":
                if len(templates) == 0:
                    print("Chưa có mẫu in nào.")
                else:
                    for i, text in enumerate(templates):
                        print(f"{i + 1}. {text}")

            elif choice == "2":
                text = input("Nhập mẫu in mới: ")
                result = add_template(templates, text)
                print("Đã thêm mẫu:", result)

            elif choice == "3":
                text = input("Nhập mẫu cần kiểm tra: ")
                text = clean(text)

                error = check_template(text)

                if error is None:
                    print("Mẫu in hợp lệ.")
                else:
                    print("Mẫu in không hợp lệ:", error)

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn từ 1 đến 4.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
