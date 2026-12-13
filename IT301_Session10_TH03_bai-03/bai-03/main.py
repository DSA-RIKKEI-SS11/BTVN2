from mau_in import make_templates, check_template, add_template


def print_menu() -> None:
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def handle_view(templates: list[str]) -> None:
    if not templates:
        print("Danh sách mẫu in đang trống.")
        return
    for idx, tpl in enumerate(templates, start=1):
        print(f"{idx}. {tpl}")


def handle_add(templates: list[str]) -> None:
    raw = input("Mẫu in: ")
    ok, msg = add_template(templates, raw)
    print(msg)


def handle_check() -> None:
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ")
        return
    raw = input("Mẫu in: ")
    ok, msg = check_template(raw)
    if mode == "1":
        print("Hợp lệ" if ok else "Không hợp lệ")
    else:
        print("Hợp lệ" if ok else msg)


def main() -> None:
    templates = make_templates()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            handle_view(templates)
        elif choice == "2":
            handle_add(templates)
        elif choice == "3":
            handle_check()
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn từ 1 đến 4.")
        print()


if __name__ == "__main__":
    main()
