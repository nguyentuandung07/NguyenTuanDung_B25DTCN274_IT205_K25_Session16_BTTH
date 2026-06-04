def display_inventory(inventory):
    """Chức năng 1: Xem danh sách túi máu trong kho"""
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7}| {'Người Hiến':<16} | {'Nhóm Máu':<8}| {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        # Bóc tách chuỗi bằng .split()
        bag_id, name, blood_type, volume, expiry = bag.split('-')
        total_volume += int(volume)
        
        # In ra bảng định dạng
        print(f"{bag_id:<7}| {name:<16} | {blood_type:<8}| {volume + ' ml':<8} | {expiry}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """Chức năng 2: Nhập túi máu mới"""
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    # 1. Nhập và kiểm tra Mã túi máu
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    for bag in inventory:
        if bag.split('-')[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    # 2. Nhập và kiểm tra Tên người hiến
    name = input("Nhập tên người hiến: ").strip().title()
    if not name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    # 3. Nhập Nhóm máu
    blood_type = input("Nhập nhóm máu: ").strip().upper()
    if not blood_type:
        print("\nLỗi: Nhóm máu không được để trống!")
        return

    # 4. Nhập và kiểm tra Thể tích
    volume_input = input("Nhập thể tích (ml): ").strip()
    try:
        volume = int(volume_input)
        if volume <= 0:
            print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
            return
    except ValueError:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    # 5. Nhập Ngày hết hạn
    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if not expiry:
        print("\nLỗi: Ngày hết hạn không được để trống!")
        return

    # Xử lý chuỗi và thêm vào list
    new_bag = "-".join([bag_id, name, blood_type, str(volume), expiry])
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu vào list là:\n{new_bag}")


def update_expiry(inventory):
    """Chức năng 3: Gia hạn / Sửa ngày hết hạn"""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        data = inventory[i].split('-')
        if data[0] == bag_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()
            # Cập nhật phần tử cuối cùng (Ngày hết hạn) trong mảng tạm
            data[4] = new_expiry
            # Nối lại thành chuỗi mới và gán đè vào List
            inventory[i] = "-".join(data)
            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag(inventory):
    """Chức năng 4: Xuất / Hủy túi máu"""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        if inventory[i].split('-')[0] == bag_id:
            inventory.pop(i)
            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def main():
    """Hàm chính điều khiển luồng chương trình (Menu)"""
    # Khởi tạo Mock Data
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == '1':
            display_inventory(blood_inventory)
        elif choice == '2':
            add_blood_bag(blood_inventory)
        elif choice == '3':
            update_expiry(blood_inventory)
        elif choice == '4':
            remove_blood_bag(blood_inventory)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()