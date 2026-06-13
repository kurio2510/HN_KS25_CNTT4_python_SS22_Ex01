import logging

def show_devices(devices):
    if not devices:
        print("Hệ thống hiện không có thiết bị nào.")
        return
    print("\n{:<6} {:<20} {:<12} {:<12} {:<12}".format(
        "ID", "Location", "Old Index", "New Index", "Status"
    ))
    for device in devices:
        print("{:<6} {:<20} {:<12} {:<12} {:<12}".format(
            device["id"],
            device["location"],
            device["old_index"],
            device["new_index"],
            device["status"]
        ))

def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    for device in devices:
        if device["id"].lower() == device_id.lower():
            while True:
                try:
                    old_index = int(input("Nhập chỉ số cũ: "))
                    if old_index < 0:
                        print("Chỉ số phải >= 0")
                        continue
                    break
                except ValueError:
                    print("Vui lòng nhập số!")

            while True:
                try:
                    new_index = int(input("Nhập chỉ số mới: "))
                    if new_index < 0:
                        print("Chỉ số phải >= 0")
                        continue
                    if new_index < old_index:
                        print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
                        continue
                    break
                except ValueError:
                    print("Vui lòng nhập số!")
            device["old_index"] = old_index
            device["new_index"] = new_index
            logging.info(f"Cập nhật chỉ số cho thiết bị {device_id}")
            print("Cập nhật thành công!")
            return
    print("ERR-E01: Không tìm thấy thiết bị.")

def activate_alert(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    for device in devices:
        if device["id"].lower() == device_id.lower():
            if device["status"] == "Overload":
                print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
                return
            consumption = device["new_index"] - device["old_index"]
            if consumption > 5000:
                device["status"] = "Overload"
                logging.warning(
                    f"Thiết bị {device_id} đã chuyển sang trạng thái Overload"
                )
                print("Kích hoạt cảnh báo thành công!")
            else:
                print("Thiết bị chưa vượt ngưỡng quá tải.")
            return

    print("ERR-E01: Không tìm thấy thiết bị.")

def calculate_energy_financials(devices):
    total_energy = 0
    for device in devices:
        total_energy += device["new_index"] - device["old_index"]
    total_cost = total_energy * 3000
    discount_percent = 0
    if total_energy >= 50000:
        discount_percent = 3
    final_cost = total_cost * (1 - discount_percent / 100)
    return total_energy, discount_percent, final_cost

def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]
    while True:
        print("\n========== ENERGY MONITOR ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính điện năng và chi phí")
        print("5. Thoát")
        print("====================================")

        try:
            choice = int(input("Chọn chức năng: "))
            if choice == 1:
                show_devices(devices)
            elif choice == 2:
                update_indices(devices)
            elif choice == 3:
                activate_alert(devices)
            elif choice == 4:
                energy, discount, cost = calculate_energy_financials(devices)
                print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
                print(f"Tổng điện tiêu thụ: {energy:,} kWh")
                print(f"Chiết khấu áp dụng: {discount}%")
                print(f"Tổng tiền sau chiết khấu: {cost:,.0f} VND")
            elif choice == 5:
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ!")
        except ValueError:
            print("Vui lòng nhập số!")

if __name__ == "__main__":
    main()