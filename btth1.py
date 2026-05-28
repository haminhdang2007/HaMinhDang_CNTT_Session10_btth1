cart = []

def add_product():
    print("\nTHÊM SẢN PHẨM")

    product_id = input("Nhập ID sản phẩm: ")
    product_name = input("Nhập tên sản phẩm: ")

    quantity = int(input("Nhập số lượng: "))
    price = float(input("Nhập đơn giá: "))

    product = [product_id, product_name, quantity, price]

    cart.append(product)

    print("Thêm sản phẩm thành công!")


def show_cart():
    print("\nGIỎ HÀNG HIỆN TẠI")

    if len(cart) == 0:
        print("Giỏ hàng đang trống!")
        return

    total = 0

    for index, product in enumerate(cart, start=1):
        product_id = product[0]
        product_name = product[1]
        quantity = product[2]
        price = product[3]

        subtotal = quantity * price
        total += subtotal

        print(f"""
Sản phẩm {index}
ID        : {product_id}
Tên       : {product_name}
Số lượng  : {quantity}
Đơn giá   : {price:,.0f} VND
Thành tiền: {subtotal:,.0f} VND
""")

    print(f"TỔNG TIỀN: {total:,.0f} VND")


def update_quantity():
    print("\nCẬP NHẬT SỐ LƯỢNG")

    product_id = input("Nhập ID sản phẩm cần cập nhật: ")

    found = False

    for product in cart:
        if product[0] == product_id:
            new_quantity = int(input("Nhập số lượng mới: "))
            product[2] = new_quantity

            print("Cập nhật thành công!")
            found = True
            break

    if not found:
        print("Không tìm thấy sản phẩm!")


def delete_product():
    print("\nXÓA SẢN PHẨM")

    product_id = input("Nhập ID sản phẩm cần xóa: ")

    found = False

    for product in cart:
        if product[0] == product_id:
            cart.remove(product)

            print("Xóa sản phẩm thành công!")
            found = True
            break

    if not found:
        print("Không tìm thấy sản phẩm!")


def calculate_total():
    total = 0

    for product in cart:
        quantity = product[2]
        price = product[3]

        total += quantity * price

    return total


def checkout():
    print("\nTHANH TOÁN")

    if len(cart) == 0:
        print("Giỏ hàng đang trống!")
        return

    show_cart()

    total = calculate_total()

    print(f"\nTổng tiền cần thanh toán: {total:,.0f} VND")

    confirm = input("Xác nhận thanh toán? (y/n): ")

    if confirm.lower() == "y":
        cart.clear()
        print("Thanh toán thành công!")
    else:
        print("Đã hủy thanh toán!")


while True:
    print("""
==============================
 SHOPEE CART MANAGEMENT CLI
==============================

1. Thêm sản phẩm
2. Xem giỏ hàng
3. Cập nhật số lượng
4. Xóa sản phẩm
5. Tính tổng tiền
6. Thanh toán
0. Thoát chương trình
""")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        show_cart()

    elif choice == "3":
        update_quantity()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        total = calculate_total()
        print(f"\nTổng tiền giỏ hàng: {total:,.0f} VND")

    elif choice == "6":
        checkout()

    elif choice == "0":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")