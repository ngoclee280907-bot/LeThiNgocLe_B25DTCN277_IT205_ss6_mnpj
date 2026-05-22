# Khởi tạo
qty_laptop = 0
qty_phone = 0
qty_tablet = 0

# Menu
while True:
    print("---------- MENU ----------")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
        print("----- BÁO CÁO TỒN KHO -----")
        print("Laptop:", qty_laptop)
        print("Phone:", qty_phone)
        print("Tablet:", qty_tablet)

        print("----- BIỂU ĐỒ TỒN KHO -----")

        print("Laptop (" + str(qty_laptop) + "): ",  end = "")
        for i in range(qty_laptop):
            print("*",  end = "")
        print()

        print("Phone (" + str(qty_phone) + "): ",  end = "")
        for i in range(qty_phone):
            print("*",  end = "")
        print()

        print("Tablet (" + str(qty_tablet) + "): ",  end = "")
        for i in range(qty_tablet):
            print("*",  end = "")
        print()

     # Nhập kho
    elif choice == 2:

        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn sản phẩm: "))
        quantity = int(input("Nhập số lượng: "))

        while quantity < 0:
            print("Số lượng không hợp lệ!")
            quantity = int(input("Nhập lại: "))

        if product == 1:
            qty_laptop += quantity
            print("Nhập Laptop thành công")

        elif product == 2:
            qty_phone += quantity
            print("Nhập Phone thành công")

        elif product == 3:
            qty_tablet += quantity
            print("Nhập Tablet thành công")

        else:
            print("Sản phẩm không hợp lệ")

    # Xuất kho
    elif choice == 3:

        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn sản phẩm: "))
        quantity = int(input("Nhập số lượng xuất: "))

        while quantity < 0:
            print("Số lượng không hợp lệ!")
            quantity = int(input("Nhập lại: "))

        if product == 1:

            if quantity > qty_laptop:
                print("Không đủ hàng")
            else:
                qty_laptop -= quantity
                print("Xuất Laptop thành công")

        elif product == 2:

            if quantity > qty_phone:
                print("Không đủ hàng")
            else:
                qty_phone -= quantity
                print("Xuất Phone thành công")

        elif product == 3:

            if quantity > qty_tablet:
                print("Không đủ hàng")
            else:
                qty_tablet -= quantity
                print("Xuất Tablet thành công")

        else:
            print("Sản phẩm không hợp lệ")

    # Cảnh báo tồn kho
    elif choice == 4:

        if qty_laptop < 10:
            print("Laptop sắp hết, còn", qty_laptop)

        if qty_phone < 10:
            print("Phone sắp hết, còn", qty_phone)

        if qty_tablet < 10:
            print("Tablet sắp hết, còn", qty_tablet)

    # Thoát
    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")

