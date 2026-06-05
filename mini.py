parking_lot = [
    {
        "id": 1,
        "plate": "30A-123.45",
        "type": 2,
        "entry_time": 8
    },
    {
        "id": 2,
        "plate": "29B-888.88",
        "type": 1,
        "entry_time": 10
    }
]

next_id = 3

while True:
    print("=" * 75)
    print("HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH".center(75))
    print("=" * 75)
    print("1. Check-in xe vào bãi")
    print("2. Báo cáo danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo biển số")
    print("4. Check-out xe ra khỏi bãi")
    print("5. Thoát chương trình")
    print("=" * 75)

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if choice == "1":
        plate = input("Nhập biển số xe: ").strip().upper()

        if plate == "":
            print("[Lỗi]: Biển số xe không được để trống!")
            continue

        if_dup = False

        for i in range(len(parking_lot)):
            if parking_lot[i]["plate"] == plate:
                if_dup = True
                print("[ERR-01]: Xe với biển số này đã tồn tại trong bãi!")
                break

        if if_dup == True:
            continue

        while True:
            vehicle_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()

            if vehicle_type == "1" or vehicle_type == "2":
                vehicle_type = int(vehicle_type)
                break

            else:
                print("[ERR-02]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

        while True:
            entry_time = input("Nhập giờ vào: ").strip()

            if entry_time.isdigit():
                entry_time = int(entry_time)

                if entry_time >= 0 and entry_time <= 24:
                    break

                else:
                    print("[Lỗi]: Giờ vào không hợp lệ!")

            else:
                print("[Lỗi]: Giờ vào không hợp lệ!")

        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }

        parking_lot.append(new_vehicle)
        next_id += 1

        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")

    elif choice == "2":
        if len(parking_lot) == 0:
            print("[Thông báo]: Bãi xe hiện đang trống.")

        else:
            print("\nDANH SÁCH XE TRONG BÃI")
            print("-" * 75)
            print(f"{'STT':<5}{'ID':<8}{'Biển số':<18}{'Loại xe':<15}{'Giờ vào':<10}")
            print("-" * 75)

            for index, value in enumerate(parking_lot):
                if value["type"] == 1:
                    type_name = "Xe máy"

                else:
                    type_name = "Ô tô"

                print(
                    f"{index + 1:<5}"
                    f"{value['id']:<8}"
                    f"{value['plate']:<18}"
                    f"{type_name:<15}"
                    f"{value['entry_time']:<10}"
                )

    elif choice == "3":
        search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()

        if search_plate == "":
            print("[Lỗi]: Biển số xe không được để trống!")
            continue

        check_id = False

        for i in range(len(parking_lot)):
            if parking_lot[i]["plate"] == search_plate:
                check_id = True
                print("\n--- Thông tin chi tiết xe ---")
                print(parking_lot[i])
                break

        if check_id == False:
            print(f"[ERR-04]: Không tìm thấy biển số {search_plate} trong hệ thống!")

    elif choice == "4":
        checkout_plate = input("Nhập biển số xe cần check-out: ").strip().upper()

        if checkout_plate == "":
            print("[Lỗi]: Biển số xe không được để trống!")
            continue

        check_id = False
        vehicle_index = -1

        for i in range(len(parking_lot)):
            if parking_lot[i]["plate"] == checkout_plate:
                check_id = True
                vehicle_index = i
                break

        if check_id == False:
            print(f"[ERR-04]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
            continue

        while True:
            exit_time = input("Nhập giờ ra: ").strip()

            if exit_time.isdigit():
                exit_time = int(exit_time)

                if exit_time < 0 or exit_time > 24:
                    print("[Lỗi]: Giờ ra không hợp lệ!")

                elif exit_time < parking_lot[vehicle_index]["entry_time"]:
                    print("[ERR-03]: Giờ ra phải sau hoặc bằng giờ vào!")

                else:
                    break

            else:
                print("[Lỗi]: Giờ ra không hợp lệ!")

        parking_duration = exit_time - parking_lot[vehicle_index]["entry_time"]

        if parking_lot[vehicle_index]["type"] == 1:
            type_name = "Xe máy"
            vehicle_rate = 3000

        else:
            type_name = "Ô tô"
            vehicle_rate = 10000

        total_fee = parking_duration * vehicle_rate

        print("\n--- THÔNG TIN THANH TOÁN ---")
        print("Biển số:", parking_lot[vehicle_index]["plate"])
        print("Loại xe:", type_name)
        print("Giờ vào:", parking_lot[vehicle_index]["entry_time"])
        print("Giờ ra:", exit_time)
        print("Thời gian gửi:", parking_duration)
        print("Tổng phí:", total_fee)

        del parking_lot[vehicle_index]

        print(f"[Success]: Xe {checkout_plate} đã check-out thành công.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("[ERR-05]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")