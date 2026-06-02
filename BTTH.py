import time

data = []
vehicle_id = 0

setting = {
    "col1": 10,
    "col2": 15,
    "col3": 15,
    "col4": 15,
    "line_length": 60
}

while True:
    select = input("""
QUẢN LÝ BÃI XE SMART PARKING
1. Check-in xe
2. Báo cáo danh sách xe
3. Tìm kiếm xe theo biển số
4. Check-out xe
5. Thoát
Nhập lựa chọn: """)

    if not select.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    match select:
        case "1":
            plate = input("Nhập biển số: ").strip()
            if not plate:
                print("Biển số không được để trống")
                continue

            if any(v["plate"] == plate for v in data):
                print("Biển số đã tồn tại")
                continue

            type_in = input("Nhập loại xe (1-Xe máy, 2-Ô tô): ").strip()

            if type_in not in ["1", "2"]:
                print("Loại xe không hợp lệ")
                continue
            try:
                entry_time = int(input("Nhập giờ vào (0-23): "))
                if entry_time < 0 or entry_time > 23:
                    raise Exception()
            except:
                print("Giờ vào không hợp lệ")
                continue

            vehicle_id += 1
            data.append({
                "id": vehicle_id,
                "plate": plate,
                "type": type_in,
                "entry_time": entry_time
            })

        case "2":
            if not data:
                print("Bãi xe trống")
                continue
            print(f"{'ID':<{setting['col1']}}|{'Biển số':<{setting['col2']}}|{'Loại xe':<{setting['col3']}}|{'Giờ vào':<{setting['col4']}}")
            print("-" * setting["line_length"])

            for v in data:
                print(f"{v['id']:<{setting['col1']}}|{v['plate']:<{setting['col2']}}|{v['type']:<{setting['col3']}}|{v['entry_time']:<{setting['col4']}}")
        case "3":
            plate = input("Nhập biển số cần tìm: ").strip()
            found = None
            for v in data:
                if v["plate"] == plate:
                    found = v
                    break
            if not found:
                print("ERR-04: Không tìm thấy xe")
            else:
                print(found)

        case "4":
            plate = input("Nhập biển số xe cần check-out: ").strip()
            index = -1
            for i, v in enumerate(data):
                if v["plate"] == plate:
                    index = i
                    break

            if index == -1:
                print("ERR-04: Không tìm thấy xe")
                continue
            try:
                exit_time = int(input("Nhập giờ ra (0-23): "))
                if exit_time < 0 or exit_time > 23:
                    raise Exception()
            except:
                print("ERR-02: Giờ không hợp lệ")
                continue
            entry_time = data[index]["entry_time"]
            if exit_time < entry_time:
                print("ERR-03: Giờ ra nhỏ hơn giờ vào")
                continue
            vehicle_type = data[index]["type"]
            duration = exit_time - entry_time
            if vehicle_type == "1":
                fee = duration * 5000
            else:
                fee = duration * 20000
            print(f"Phí gửi xe: {fee}")
            data.pop(index)

        case "5":
            print("Đã thoát")
            break

        case _:
            print("Lựa chọn không hợp lệ")