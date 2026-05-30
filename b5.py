product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            print("Danh sách sản phẩm hiện tại:")

            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")

            for index, product in enumerate(product_list, start = 1):

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Đổi trả: {product['returned']} | Giảm giá: {product['discount']}% | Trạng thái: {status}")

        case 2:
            product_id_buy = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

            if product_id_buy in [product["product_id"] for product in product_list]:

                for product in product_list:

                    if product["product_id"] == product_id_buy:

                        quantity_buy = input("Nhập số lượng khách mua: ")

                        if not quantity_buy.isdigit():
                            print("Số lượng mua không hợp lệ")
                            continue

                        quantity_buy = int(quantity_buy)

                        if quantity_buy <= 0:
                            print("Số lượng mua không hợp lệ")
                            continue

                        if quantity_buy > product["quantity"]:
                            print("Số lượng trong kho không đủ để bán")

                        else:
                            final_price = product["price"] * (100 - product["discount"]) / 100
                            total_price = final_price * quantity_buy

                            product["quantity"] -= quantity_buy
                            product["sold"] += quantity_buy

                            print(f"Tổng tiền khách cần thanh toán: {int(total_price)}")

            else:
                print("Không tìm thấy sản phẩm cần bán")

        case 3:
            product_id_return = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()

            if product_id_return in [product["product_id"] for product in product_list]:

                for product in product_list:

                    if product["product_id"] == product_id_return:

                        quantity_return = input("Nhập số lượng đổi/trả: ")

                        if not quantity_return.isdigit():
                            print("Số lượng đổi/trả không hợp lệ")
                            continue

                        quantity_return = int(quantity_return)

                        if quantity_return <= 0:
                            print("Số lượng đổi/trả không hợp lệ")
                            continue

                        if quantity_return > product["sold"]:
                            print("Số lượng đổi/trả không được vượt quá số lượng đã bán")

                        else:
                            refund_price = product["price"] * (100 - product["discount"]) / 100
                            refund_money = refund_price * quantity_return

                            product["sold"] -= quantity_return
                            product["quantity"] += quantity_return
                            product["returned"] += quantity_return

                            print(f"Số tiền hoàn lại: {int(refund_money)}")

            else:
                print("Không tìm thấy sản phẩm cần đổi trả")

        case 4:
            product_id_discount = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()

            if product_id_discount in [product["product_id"] for product in product_list]:

                for product in product_list:

                    if product["product_id"] == product_id_discount:

                        discount = input("Nhập phần trăm giảm giá: ")

                        if not discount.isdigit():
                            print("Phần trăm giảm giá không hợp lệ")
                            continue

                        discount = int(discount)

                        if discount < 0 or discount > 70:
                            print("Phần trăm giảm giá không hợp lệ")
                            continue

                        product["discount"] = discount

                        print("Cập nhật giảm giá thành công")

            else:
                print("Không tìm thấy sản phẩm")

        case 5:
            product_id_add = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            if product_id_add in [product["product_id"] for product in product_list]:

                for product in product_list:

                    if product["product_id"] == product_id_add:

                        quantity_add = input("Nhập số lượng nhập thêm: ")

                        if not quantity_add.isdigit():
                            print("Số lượng nhập kho không hợp lệ")
                            continue

                        quantity_add = int(quantity_add)

                        if quantity_add <= 0:
                            print("Số lượng nhập kho không hợp lệ")
                            continue

                        product["quantity"] += quantity_add

                        print("Nhập kho thành công")

            else:
                print("Không tìm thấy sản phẩm cần nhập kho")



        case 6:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập laih")