import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player_dict):
    salary = player_dict["salary"]
    status = player_dict.get("status", "Unknown")
    return salary if status == "Active" else salary * 0.5 if status == "Benched" else salary

def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    
    for player in roster_list:
        p_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        status = player.get("status", "Unknown")
        salary = f"{player.get('salary', 0):,}"
        d_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{p_id:<8} | {d_name:<20} | {role:<15} | {salary:<12} | {status}")
    
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    p_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if any(p.get("player_id") == p_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {p_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {p_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: ").strip())
            if salary <= 0: raise ValueError
            break
        except ValueError:
            print("\nLương phải là số dương.")
            logging.warning("Failed to sign player - Invalid salary input")

    roster_list.append({"player_id": p_id, "name": name, "role": role, "salary": salary, "status": "Active"})
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    p_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = next((p for p in roster_list if p.get("player_id") == p_id), None)
            
    if not player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {p_id}.")
        logging.warning(f"Failed to update player - Player ID {p_id} not found")
        return

    print(f"\nTuyển thủ: {player.get('name')}\nLương: {player.get('salary'):,}\nTrạng thái: {player.get('status')}")
    print("1. Cập nhật lương\n2. Cập nhật trạng thái")
    choice = input("Chọn (1-2): ").strip()
    
    if choice == "1":
        while True:
            try:
                new_s = float(input("Nhập lương mới: ").strip())
                if new_s <= 0: continue
                old_s = player["salary"]
                player["salary"] = new_s
                logging.info(f"Updated player {p_id} salary from {old_s} to {new_s}")
                break
            except ValueError: continue
    elif choice == "2":
        s_choice = input("Chọn trạng thái (1: Active, 2: Benched): ").strip()
        player["status"] = "Active" if s_choice == "1" else "Benched"
        logging.info(f"Updated player {p_id} status to {player['status']}")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total = 0.0
    for p in roster_list:
        try:
            actual = calculate_actual_pay(p)
            total += actual
            print(f"{p['player_id']:<8} | {p['name']:<15} | {p['status']:<10} | {p['salary']:<12,} | {actual:,}")
        except KeyError as e:
            print("Lỗi: Thiếu dữ liệu.")
            logging.error(f"Missing key: {str(e)}")
            return

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total:,}")
    logging.info(f"Generated monthly payroll report. Total: {total}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình\n2. Chiêu mộ\n3. Cập nhật\n4. Báo cáo\n5. Thoát")
        choice = input("Chọn (1-5): ").strip()
        if choice == "1": display_roster(roster)
        elif choice == "2": sign_player(roster)
        elif choice == "3": update_player_status(roster)
        elif choice == "4": generate_payroll_report(roster)
        elif choice == "5": break

if __name__ == "__main__":
    main()
