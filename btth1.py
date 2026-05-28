cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("\n===== MENU =====")
    print("1. Xem gio hang")
    print("2. Them san pham")
    print("3. Cap nhat so luong")
    print("4. Xoa san pham")
    print("5. Thoat")
    choice = input("Nhap lua chon: ")
    if choice == "1":
        if len(cart_items) == 0:
            print("Gio hang trong")
        else:
            total_quantity = 0
            total_money = 0
            print("\n===== CHI TIET GIO HANG =====")
            print("{:<10}{:<25}{:<15}{:<15}{:<15}".format(
                "Ma",
                "Ten san pham",
                "So luong",
                "Don gia",
                "Thanh tien"
            ))
            for item in cart_items:
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]
                money = quantity * price
                total_quantity += quantity
                total_money += money
                print("{:<10}{:<25}{:<15}{:<15}{:<15}".format(
                    product_id,
                    product_name,
                    quantity,
                    price,
                    money
                ))
            print("\nTong so luong:", total_quantity)
            print("Tong tien:", total_money, "VND")
    elif choice == "2":
        product_id = input("Nhap ma san pham: ")
        product_name = input("Nhap ten san pham: ")
        quantity = input("Nhap so luong: ")
        price = input("Nhap don gia: ")
        if quantity.isdigit() == False or price.isdigit() == False:
            print("So luong hoac don gia khong hop le")
        else:
            quantity = int(quantity)
            price = int(price)
            if quantity <= 0 or price < 0:
                print("So luong hoac don gia khong hop le")
            else:
                found = False
                for item in cart_items:
                    if item[0] == product_id:
                        item[2] += quantity
                        found = True
                        print("Da cong don so luong")
                        break
                if found == False:
                    cart_items.append([
                        product_id,
                        product_name,
                        quantity,
                        price
                    ])
                    print("Them san pham thanh cong")
    elif choice == "3":
        product_id = input("Nhap ma san pham: ")
        new_quantity = input("Nhap so luong moi: ")
        if new_quantity.isdigit() == False:
            print("So luong khong hop le")
        else:
            new_quantity = int(new_quantity)
            if new_quantity <= 0:
                print("So luong phai > 0")
            else:
                found = False
                for item in cart_items:
                    if item[0] == product_id:
                        item[2] = new_quantity
                        found = True
                        print("Cap nhat thanh cong")
                        break
                if found == False:
                    print("Ma san pham khong ton tai trong gio hang")
    elif choice == "4":
        product_id = input("Nhap ma san pham can xoa: ")
        found = False
        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Xoa thanh cong")
                break
        if found == False:
            print("Ma san pham khong ton tai trong gio hang")

    elif choice == "5":
        print("Thoat chuong trinh")
        break
    else:
        print("Lua chon khong hop le")