def display_orders(orders):
    if len(orders) == 0:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return
    print("—— DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ——")
    print(f"{'MÃ ĐƠN':<10}| {'TÊN ĐẠI LÝ':<20}| {'GIÁ TRỊ (VND)':<15}| {'TRẠNG THÁI'}")
    print("-" * 65)
    for order in orders:
        print(f"{order['id']:<10}| {order['name']:<20}| {order['price']:<15}| {order['status']}")
    print("-" * 65)

def create_order(orders):
    print("—— TẠO MỚI ĐƠN HÀNG ——")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if order_id == "":
            print("Mã đơn hàng không được để trống!")
            continue
        break
    for order in orders:
        if order["id"] == order_id:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return
    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if agent_name == "":
            print("Tên đại lý không được để trống!")
            continue
        break
    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price <= 0:
                print("Giá trị đơn hàng phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Giá trị đơn hàng phải là số nguyên!")
    orders.append({
        "id": order_id,
        "name": agent_name,
        "price": price,
        "status": "Unpaid"
    })
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

def update_payment_status(orders):
    print("—— CẬP NHẬT TRẠNG THÁI THANH TOÁN ——")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()
    for order in orders:
        if order["id"] == order_id:
            print(f"Tìm thấy đơn hàng của: {order['name']} (Giá trị: {order['price']})")
            if order["status"] == "Paid":
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
                return
            order["status"] = "Paid"
            print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            return
    print(f"[Lỗi]: Không tìm thấy đơn hàng mang mã {order_id}! (ERR-03)")

def calculate_revenue_discount(orders):
    total_revenue = 0
    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]
    discount_percent = 5 if total_revenue >= 100000000 else 0
    discount_amount = total_revenue * discount_percent / 100
    return total_revenue, discount_percent, discount_amount

def display_menu():
    print("\nQUẢN LÝ ĐƠN HÀNG - AGENT ORDER")
    print("1. Xem danh sách đơn hàng hiện có")
    print("2. Tạo mới đơn hàng đại lý")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu & Chiết khấu")
    print("5. Thoát chương trình")

def main():
    orders = [
        {"id": "HD01", "name": "Dai ly Hoang Long", "price": 45000000, "status": "Paid"},
        {"id": "HD02", "name": "Tap hoa Minh Thu", "price": 15000000, "status": "Unpaid"}
    ]
    while True:
        display_menu()
        choice = int(input("Mời chọn chức năng (1-5): "))
        match choice:
            case "1":
                display_orders(orders)

            case "2":
                create_order(orders)

            case "3":
                update_payment_status(orders)

            case "4":
                revenue, discount_percent, discount_amount = calculate_revenue_discount(orders)

                print("—— BÁO CÁO DOANH THU ——")
                print(f"+ Tổng doanh thu thực tế: {revenue:,} VND")
                print(f"+ Tỷ lệ chiết khấu: {discount_percent}%")
                print(f"+ Số tiền chiết khấu: {discount_amount:,.0f} VND")

            case "5":
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                print("[Chương trình kết thúc]")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

main()