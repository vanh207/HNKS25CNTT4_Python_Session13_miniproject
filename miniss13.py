parking_lot = []
next_id = 1

while True:
    print("\n" + "=" * 50)
    print("       HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH")
    print("=" * 50)
    print("1. Check-in (Gửi xe)")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out (Lấy xe)")
    print("5. Thoát")
    print("=" * 50)
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        print("\n--- CHECK-IN (GỬI XE) ---")
        
        plate = input("Nhập biển số xe: ").strip()
        if plate == "":
            print("[ERR-01] Biển số không được để trống.")
            continue
        
        found = False
        for car in parking_lot:
            if car["plate"] == plate:
                found = True
                break
        if found:
            print("[ERR-03] Biển số đã có trong bãi. Vui lòng kiểm tra lại.")
            continue
        
        while True:
            car_type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ")
            if car_type_input == "":
                print("[ERR-01] Loại xe không được để trống.")
                continue
            if car_type_input == "1":
                car_type = 1
                type_name = "Xe máy"
                break
            elif car_type_input == "2":
                car_type = 2
                type_name = "Ô tô"
                break
            else:
                print("Lỗi: Chỉ được nhập 1 hoặc 2. Vui lòng nhập lại.")
        
        while True:
            entry_time_input = input("Nhập giờ vào (0-23): ")
            if entry_time_input == "":
                print("[ERR-01] Giờ vào không được để trống.")
                continue
            
            is_number = True
            for ch in entry_time_input:
                if ch < '0' or ch > '9':
                    is_number = False
                    break
            
            if not is_number:
                print("Lỗi: Vui lòng nhập số (0-23).")
                continue
            
            entry_time = int(entry_time_input)
            if entry_time < 0 or entry_time > 23:
                print("Lỗi: Giờ phải từ 0 đến 23. Vui lòng nhập lại.")
                continue
            break
        
        car_info = {
            "id": next_id,
            "plate": plate,
            "type": car_type,
            "type_name": type_name,
            "entry_time": entry_time
        }
        parking_lot.append(car_info)
        print(f"\nCheck-in thành công! Mã vé: {next_id}")
        print(f"Biển số: {plate} | Loại: {type_name} | Giờ vào: {entry_time}:00")
        next_id += 1
    
    elif choice == "2":
        print("\n--- BÁO CÁO TỒN KHO ---")
        
        if len(parking_lot) == 0:
            print("[ERR-02] Bãi xe hiện đang trống.")
        else:
            print("-" * 55)
            print("ID    Biển số          Loại xe       Giờ vào")
            print("-" * 55)
            for car in parking_lot:
                id_str = str(car["id"])
                plate_str = car["plate"]
                type_str = car["type_name"]
                time_str = str(car["entry_time"]) + ":00"
                
                print(id_str + " " * (6 - len(id_str)) + plate_str + " " * (16 - len(plate_str)) + type_str + " " * (13 - len(type_str)) + time_str)
            print("-" * 55)
            print("Tổng số xe đang gửi: " + str(len(parking_lot)))
    
    elif choice == "3":
        print("\n--- TÌM KIẾM XE ---")
        
        search_plate = input("Nhập biển số cần tìm: ").strip()
        if search_plate == "":
            print("[ERR-01] Biển số không được để trống.")
            continue
        
        found_car = None
        for car in parking_lot:
            if car["plate"] == search_plate:
                found_car = car
                break
        
        if found_car == None:
            print("[ERR-04] Không tìm thấy xe có biển số: " + search_plate)
        else:
            print("\n>>> THÔNG TIN XE <<<")
            print("ID vé: " + str(found_car["id"]))
            print("Biển số: " + found_car["plate"])
            print("Loại xe: " + found_car["type_name"])
            print("Giờ vào: " + str(found_car["entry_time"]) + ":00")
    
    elif choice == "4":
        print("\n--- CHECK-OUT (LẤY XE) ---")
        
        out_plate = input("Nhập biển số xe: ").strip()
        if out_plate == "":
            print("[ERR-01] Biển số không được để trống.")
            continue
        
        found_index = -1
        found_car = None
        i = 0
        while i < len(parking_lot):
            if parking_lot[i]["plate"] == out_plate:
                found_index = i
                found_car = parking_lot[i]
                break
            i = i + 1
        
        if found_car == None:
            print("[ERR-04] Không tìm thấy xe có biển số: " + out_plate)
            continue
        
        while True:
            exit_time_input = input("Nhập giờ ra (0-23): ")
            if exit_time_input == "":
                print("[ERR-01] Giờ ra không được để trống.")
                continue
            
            is_number = True
            for ch in exit_time_input:
                if ch < '0' or ch > '9':
                    is_number = False
                    break
            
            if not is_number:
                print("Lỗi: Vui lòng nhập số (0-23).")
                continue
            
            exit_time = int(exit_time_input)
            if exit_time < 0 or exit_time > 23:
                print("Lỗi: Giờ phải từ 0 đến 23. Vui lòng nhập lại.")
                continue
            break
        
        if exit_time < found_car["entry_time"]:
            print("[ERR-05] Giờ ra không thể nhỏ hơn giờ vào. Vui lòng nhập lại.")
            continue
        
        hours = exit_time - found_car["entry_time"]
        if hours == 0:
            hours = 1
        
        if found_car["type"] == 1:
            if hours <= 3:
                fee = 5000
            else:
                fee = 5000 + (hours - 3) * 2000
        else:
            if hours <= 3:
                fee = 20000
            else:
                fee = 20000 + (hours - 3) * 10000
        
        parking_lot.pop(found_index)
        
        print("\n" + "=" * 40)
        print("           HÓA ĐƠN CHECK-OUT")
        print("=" * 40)
        print("Biển số: " + found_car["plate"])
        print("Loại xe: " + found_car["type_name"])
        print("Giờ vào: " + str(found_car["entry_time"]) + ":00")
        print("Giờ ra: " + str(exit_time) + ":00")
        print("Số giờ: " + str(hours))
        print("Thành tiền: " + "{:,}".format(fee) + " VND")
        print("=" * 40)
        print("Cảm ơn quý khách! Hẹn gặp lại!")
    
    elif choice == "5":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break
    
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập 1, 2, 3, 4 hoặc 5.")