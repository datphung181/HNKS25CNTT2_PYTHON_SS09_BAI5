order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

menu = """
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
"""

while True:
    print(menu)
    choice = input('Nhập lựa chọn của bạn (1-5): ')
    
    if choice.isdigit():
        choice = int(choice)
    else:
        print('Vui lòng nhập số theo đúng yêu cầu (không nhập số)')
    
    match choice:
        case 1:
            print('-' * 36)
            if order_list:
                print('Danh sách đơn hàng hiện tại:')
                for index, order in enumerate(order_list, start=1):
                    print(f'{index}. {order}')
            else:
                print('Danh sách đơn hàng hiện đang trống')
        case 2:
            find_id = input("Mời bạn nhập mã cần gán tài xế: ").upper()
            found = False

            for index, order in enumerate(order_list):

                if find_id in order:
                    found = True

                    if 'PENDING' in order:
                        order_list[index] = order.replace('PENDING', 'ASSIGNED')
                        print('Đã gán tài xế thành công')
                    else:
                        print('Chỉ có thể gán tài xế cho đơn hàng ở trạng thái PENDING')

            if found == False:
                print("KHÔNG TÌM THẤY MÃ ĐƠN HÀNG!!")
        case 3:
            find_id = input("Mời bạn nhập mã cần cập nhật: ").upper()
            found = False

            for index, order in enumerate(order_list):

                if find_id in order:
                    found = True

                    if 'PENDING' in order:
                        print('Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng')
                    elif 'COMPLETED' in order:
                        print('Đơn hàng đã hoàn tất, không thể cập nhật tiếp')
                    elif 'CANCELLED' in order:
                        print('Đơn hàng đã bị hủy, không thể cập nhật')
                    elif 'ASSIGNED' in order:
                        order_list[index] = order.replace('ASSIGNED', 'DELIVERING')
                        print('Đã cập nhật thành công!')
                    elif 'DELIVERING' in order:
                        order_list[index] = order.replace('DELIVERING', 'COMPLETED')
                        print('Đã cập nhật thành công!')
                    else:
                        print('TRẠNG THÁI KHÔNG HỢP LỆ!!!')

        case 4:
            find_id = input("Mời bạn nhập mã cần cập nhật: ").upper()
            found = False

            for index, order in enumerate(order_list):

                if find_id in order:
                    found = True

                    if 'PENDING' in order:
                        order_list[index] = order.replace('PENDING', 'CANCELLED')
                        print('Đã hủy đơn hàng thành công!')
                    elif 'COMPLETED' in order:
                        print('Đơn hàng đã hoàn tất, không thể hủy')
                    elif 'ASSIGNED' in order:
                        order_list[index] = order.replace('ASSIGNED', 'CANCELLED')
                        print('Đã cập nhật thành công!')
                    elif 'DELIVERING' in order:
                        print('Đơn hàng đang được giao, không thể hủy.')
                    elif 'CANCELLED' in order:
                        print('Đơn hàng đã được hủy trước đó.')
                    else:
                        print('TRẠNG THÁI KHÔNG HỢP LỆ!!!')
        case 5:
            print("Thoát chương trình! Hẹn gặp lại")
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')