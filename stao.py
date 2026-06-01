raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "


while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice not in ["1", "2", "3", "4"]:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue

    if choice == "1":
        print("\nDỮ LIỆU GỐC:")
        print(raw_batch)

    elif choice == "2":

        products = raw_batch.split(";")

        total_products = len(products)
        valid_count = 0

        print(
            f"\n{'MÃ SP':<10}"
            f"{'XUẤT XỨ':<10}"
            f"{'NĂM SX':<10}"
            f"{'SERIAL':<10}"
            f"{'TRẠNG THÁI'}"
        )

        print("-" * 60)

        for product in products:

            product = product.strip().upper()

            product_code, country, year, serial = product.split("-")

            year = "20" + year

            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"

            print(
                f"{product_code:<10}"
                f"{country:<10}"
                f"{year:<10}"
                f"{serial:<10}"
                f"{status}"
            )

        print()
        print(
            f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / "
            f"Tổng số {total_products} sản phẩm."
        )

    elif choice == "3":

        search_serial = input(
            "Nhập 2 số cuối của Serial cần tìm: "
        ).strip()

        found = False

        products = raw_batch.split(";")

        for product in products:

            product = product.strip().upper()

            product_code, country, year, serial = product.split("-")

            year = "20" + year

            if serial.isdigit():
                status = "Pass"
            else:
                status = "Lỗi Serial - Reject"

            if serial[-2:] == search_serial:

                print("\nTHÔNG TIN SẢN PHẨM")

                print("MÃ SP:", product_code)
                print("XUẤT XỨ:", country)
                print("NĂM SX:", year)
                print("SERIAL:", serial)
                print("TRẠNG THÁI:", status)

                found = True

        if not found:
            print("Không tìm thấy sản phẩm phù hợp")

    else:
        print("Đóng ca kiểm kho. Chào tạo biệt!")
        break