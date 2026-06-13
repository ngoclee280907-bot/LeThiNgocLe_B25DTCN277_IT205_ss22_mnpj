import logging

logging.basicConfig(
    filename="energy.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

def show_devices(devices):
    if not devices:
        print("Hệ thống chưa có dữ liệu thiết bị.")
        return

    print(f"{'ID':<10}{'Location':<25}{'Old':<10}{'New':<10}{'Status':<15}")

    for device in devices:
        print(f"{device['id']:<10}{device['location']:<25}{device['old_index']:<10}{device['new_index']:<10}{device['status']:<15}")

def input_non_negative(message):
    while True:
        try:
            value = int(input(message))
            if value < 0:
                print("Giá trị phải >= 0.")
                continue
            return value
        except ValueError:
            print("Dữ liệu không hợp lệ.")

def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    for device in devices:
        if device["id"] == device_id:
            while True:
                old_index = input_non_negative("Nhập chỉ số cũ: ")
                new_index = input_non_negative("Nhập chỉ số mới: ")
                if new_index < old_index:
                    print("ERR-E02: Chỉ số mới phải >= chỉ số cũ.")
                    continue
                device["old_index"] = old_index
                device["new_index"] = new_index
                logging.info(f"Cập nhật chỉ số cho thiết bị {device_id}")
                print("Cập nhật thành công.")
                return
    print("ERR-E01: Không tìm thấy thiết bị.")

def activate_overload(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    for device in devices:
        if device["id"] == device_id:
            if device["status"] == "Overload":
                print("ERR-E04: Thiết bị đã quá tải từ trước.")
                return
            consumption = device["new_index"] - device["old_index"]
            if consumption > 5000:
                device["status"] = "Overload"
                logging.warning(f"Thiết bị {device_id} chuyển sang trạng thái Overload")
                print("Kích hoạt cảnh báo thành công.")
            else:
                print("Thiết bị chưa vượt ngưỡng quá tải.")
            return
    print("ERR-E01: Không tìm thấy thiết bị.")

def calculate_energy_financials(devices):
    total_kwh = 0
    for device in devices:
        total_kwh += device["new_index"] - device["old_index"]
    discount = 3 if total_kwh >= 50000 else 0
    total_cost = total_kwh * 3000
    final_cost = total_cost * (1 - discount / 100)
    return total_kwh, discount, final_cost

def main():
    devices = [
        {"id": "M01","location": "Mechanical Shop A","old_index": 1200,"new_index": 4500,"status": "Normal"},
        {"id": "M02","location": "Assembly Line B","old_index": 2300,"new_index": 8500,"status": "Overload"}
    ]

    while True:
        print("""
        ===== SMART ENERGY MONITOR =====
        1. Xem danh sách thiết bị
        2. Cập nhật chỉ số điện
        3. Kích hoạt cảnh báo quá tải
        4. Tính tổng điện & chi phí
        5. Thoát
        """)
        try:
            choice = int(input("Chọn chức năng: "))
            match choice:
                case 1:
                    show_devices(devices)
                case 2:
                    update_indices(devices)
                case 3:
                    activate_overload(devices)
                case 4:
                    total_kwh, discount, total_cost = (
                        calculate_energy_financials(devices)
                    )
                    print(f"Tổng điện tiêu thụ: {total_kwh} kWh")
                    print(f"Chiết khấu: {discount}%")
                    print(f"Tổng tiền sau chiết khấu: {total_cost:,.0f} VND")
                case 5:
                    print("Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ.")
        except ValueError:
            print("Vui lòng nhập số.")


if __name__ == "__main__":
    main()