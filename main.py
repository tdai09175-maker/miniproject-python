parking_list = []

while True:
    print("\n" + "=" * 50)
    print("SMART PARKING SYSTEM")
    print("=" * 50)
    print("1. Check-in")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out")
    print("5. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("ERR-01: Vui lòng nhập số nguyên.")
        continue

    # ================= CHECK-IN =================
    if choice == 1:
        print("\n===== CHECK-IN =====")

        while True:
            plate = input("Nhập biển số xe: ").strip()

            if plate == "":
                print("ERR-02: Biển số không được để trống.")
                continue

            duplicate = False

            for vehicle in parking_list:
                if vehicle["plate"].lower() == plate.lower():
                    duplicate = True
                    break

            if duplicate:
                print("ERR-03: Biển số đã tồn tại trong bãi xe.")
            else:
                break

        while True:
            try:
                vehicle_type = int(
                    input("Nhập loại xe (1-Xe máy | 2-Ô tô): ")
                )

                if vehicle_type == 1:
                    vehicle_type = "Xe máy"
                    break
                elif vehicle_type == 2:
                    vehicle_type = "Ô tô"
                    break
                else:
                    print("ERR-05: Chỉ được nhập 1 hoặc 2.")

            except ValueError:
                print("ERR-01: Vui lòng nhập số nguyên.")

        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-23): "))
                if entry_time < 0:
                    print("ERR-08: Giờ không hợp lệ.")
                else:
                    break
            except ValueError:
                print("ERR-01: Vui lòng nhập số nguyên.")

        if len(parking_list) == 0:
            new_id = 1
        else:
            new_id = parking_list[-1]["id"] + 1

        vehicle = {
            "id": new_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }

        parking_list.append(vehicle)

        print("\nCHECK-IN THÀNH CÔNG")
        print(vehicle)

    # ================= BÁO CÁO =================
    elif choice == 2:
        print("\n===== DANH SÁCH XE TRONG BÃI =====")

        if len(parking_list) == 0:
            print("ERR-06: Bãi xe hiện đang trống.")
        else:
            print("-" * 60)
            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<15}"
                f"{'LOẠI XE':<15}"
                f"{'GIỜ VÀO':<10}"
            )
            print("-" * 60)

            for vehicle in parking_list:
                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<15}"
                    f"{vehicle['type']:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

            print("-" * 60)
            print(f"Tổng số xe trong bãi: {len(parking_list)}")

    # ================= TÌM KIẾM =================
    elif choice == 3:
        print("\n===== TÌM KIẾM XE =====")

        plate = input("Nhập biển số cần tìm: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống.")
            continue

        found = None

        for vehicle in parking_list:
            if vehicle["plate"].lower() == plate.lower():
                found = vehicle
                break

        if found:
            print("\nTHÔNG TIN XE:")
            print(found)
        else:
            print("ERR-04: Không tìm thấy xe.")

    # ================= CHECK-OUT =================
    elif choice == 4:
        print("\n===== CHECK-OUT =====")

        plate = input("Nhập biển số xe: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống.")
            continue

        found = None

        for vehicle in parking_list:
            if vehicle["plate"].lower() == plate.lower():
                found = vehicle
                break

        if found is None:
            print("ERR-04: Không tìm thấy xe.")
            continue

        while True:
            try:
                exit_time = int(input("Nhập giờ ra: "))

                if exit_time < found["entry_time"]:
                    print(
                        "ERR-07: Giờ ra phải lớn hơn hoặc bằng giờ vào."
                    )
                else:
                    break

            except ValueError:
                print("ERR-01: Vui lòng nhập số nguyên.")

        parking_hours = exit_time - found["entry_time"]

        if found["type"] == "Xe máy":
            fee = parking_hours * 5000
        else:
            fee = parking_hours * 20000

        parking_list.remove(found)

        print("\n===== THANH TOÁN =====")
        print(f"ID: {found['id']}")
        print(f"Biển số: {found['plate']}")
        print(f"Loại xe: {found['type']}")
        print(f"Giờ vào: {found['entry_time']}")
        print(f"Giờ ra: {exit_time}")
        print(f"Số giờ gửi: {parking_hours}")
        print(f"Phí gửi xe: {fee:,} VNĐ")

        print("\nCHECK-OUT THÀNH CÔNG")

    # ================= THOÁT =================
    elif choice == 5:
        print("Cảm ơn bạn đã sử dụng hệ thống.")
        break

    # ================= SAI MENU =================
    else:
        print("ERR-09: Lựa chọn không hợp lệ.")