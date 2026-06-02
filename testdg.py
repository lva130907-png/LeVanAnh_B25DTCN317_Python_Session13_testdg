list_car = [
    {
        "id": 1,
        "type": "Xe may",
        "owner": "Nguyen Van A"
    },

    {
        "id": 2,
        "type": "O to",
        "owner": "Tran Van B"
    }
]

while True:
    print(""" 
===============================================
        QUÁN LÝ BÃI XE - SMART PARKING
===============================================
    1. Thêm xe mới vào bãi
    2. Hiển thị danh sách xe trong bãi
    3. Tìm kiếm xe theo mã (id)
    4. Xóa xe khỏi bãi ( khi xe ra )
    5. Thoát chương trình
 """)
    choose = input("Nhập lựa chọn của bạn: ").strip()
    
    if choose == "1":
        while True:
            type_new = input("Loại xe: ").strip()
            if type_new == "":
                print("Loại xe không được để trống . Xin vui lòng nhập lại!")
            else:
                break

        while True:
            owner_new = input("Chủ xe: ").strip()
            if owner_new == "":
                print("Chủ xe không được để trống . Xin vui lòng nhập lại!")
            else:
                break
        
        new_car = {
            "id": len(list_car) + 1,
            "type": type_new,
            "owner": owner_new
        }

        list_car.append(new_car)
        print("Đã thêm thành công!!!")

    elif choose == "2":
        if not list_car:
            print("Bãi xe hiện đang trống!")
        else:
            print(f"{'ID' :<10} | {'Loại xe' :<10} | {'Chủ xe' :<10}")
            print("-----------------------------------------")
            for index, car in enumerate(list_car):
                print(f"{index + 1 :<10} | {car['type'] :<10} | {car['owner']} ")

    elif choose == "3":
        search_id = input("Nhập ID bạn muốn tìm kiếm: ").strip()
        flag = False
        for car in list_car:
            if search_id == str(car["id"]):
                flag = True
                print(f"Thông tin chi tiết của xe: {car} ")
                break
        if flag == False:
            print(f"Không tìm thấy xe có ID {search_id}")
        
    elif choose == "4":
        remove_id = input("Nhập ID bạn muốn xóa: ").strip()
        flag = False
        for car in list_car:
            if remove_id == str(car["id"]):
                flag = True
                list_car.remove(car)
                print(f"Đã xóa xe ID {remove_id} thành công!")
                break
        if flag == False:
            print(f"Không tìm thấy xe để xóa!")            

    elif choose == "5":
        print("Thoát chương trình...")
        break
    else:
        print("Lựa chọn không hợp lệ. Hãy thử lại!")

