""" (1) Phân tích và thiết kế giải pháp (Bắt buộc)
Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
input: menu(str), menu mini (str), mã đơn hàng(str), trạng thái đơn hàng(str), vị trí(str)
output: 
danh sách đơn hàng
thêm, sửa, xóa báo thành công hoặc lỗi
thống kê trạng thái
Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
list: lưu danh sách
append(): thêm vào cuối danh sách
pop(): xóa đơn hàng
strip(): xóa khoảng trắng đầu cuối
upper(): in hoa
isdigit(): 
Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
khởi tạo order list
hiện menu
nhập lựa chọn
cn1: rỗng -> báo danh sách rỗng
hoặc hiện đơn hàng
cn2: 
menu cập nhật
1 -> nhập mã đơn, trạng thái -> chuẩn hóa -> thêm vào list
2 -> nhập vị trí -> kiểm tra hợp lệ -> hợp lệ: nhập thông tin mới, cập nhật
3 -> nhập vị trí -> kiểm tra hợp lệ -> hợp lệ: xóa đơn hàng pop()
4 -> quay lại menu
cn3: 
duyệt danh sách
đếm số lượng trạng thái
hiện thống kê
cn4: thoát chương trình
"""
# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý các Edge cases đã nêu ở trên.
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    menu = input("Nhập chức năng: ")
    print()

    match menu:
        case "1":
            print("Danh sách đơn hàng hiện tại:")
            if (order_list == []):
                print("Danh sách đơn hàng hiện đang trống.")
            for index, value in enumerate(order_list, start=1):
                print(f"{index}. {value}")
            print()
        case "2":
            while True:
                print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                menu_mini = input("Nhập lựa chọn: ")

                match menu_mini:
                    case "1":
                        user_id_order = input("Nhập mã đơn hàng: ").strip().upper()
                        user_status_order = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        user_add_order = user_id_order + " - " + user_status_order
                        order_list.append(user_add_order)
                        print("Thêm đơn hàng thành công")
                        print()
                    case "2":
                        position = input("Nhập vị trí đơn hàng cần sửa: ").strip()

                        if (not position.isdigit()):
                            print("Vị trí không hợp lệ")
                        else:
                            position = int(position)
                            if (position < 1 or position > len(order_list)):
                                print("Không tồn tại vị trí này")
                            else:
                                new_order_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                                new_order_status = input("Nhập trạng thái mới của đơn hàng: ").strip().upper()
                                update_order = new_order_id + " - " + new_order_status
                                order_list[position - 1] = update_order
                                print("Cập nhật thành công")
                        print()
                    case "3":
                        position = input("Nhập vị trí cần xóa: ").strip()
                        if (not position.isdigit()):
                            print("Vị trí không hợp lệ")
                        else:
                            position = int(position)
                            if (position < 1 or position > len(order_list)):
                                print("Không tồn đơn hàng tại vị trí")
                            else:
                                delete_order = order_list.pop(position - 1)
                                print(f"Xóa đơn hàng: {delete_order}")
                        print()
                    case "4":
                        print("Quay lại menu chính")
                        print()
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")
            print()
        case "3":
            count_pending = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0
            for order in order_list:
                if ("PENDING" in order):
                    count_pending += 1
                if ("DELIVERING" in order):
                    count_delivering += 1
                if ("COMPLETED" in order):
                    count_completed += 1
                if ("CANCELLED" in order):
                    count_cancelled += 1
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {count_pending}")
            print(f"DELIVERING: {count_delivering}")
            print(f"COMPLETED: {count_completed}")
            print(f"CANCELLED: {count_cancelled}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            print()
        case "4":
            print("Thoát chương trình")
            print()
            break
        case _:
            print("Lựa chọn không hợp lệ")