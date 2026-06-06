teams_list = []
match_schedule = []

def nhap_danh_sach_doi():
    print("\n--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    if not raw_input.strip():
        print("Danh sách nhập vào không được để trống.")
        return
        
    raw_teams = [team.strip().upper() for team in raw_input.split(',')]
    
    unique_teams = []
    for team in raw_teams:
        if team and team not in unique_teams:
            unique_teams.append(team)
            
    global teams_list
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def tao_lich_thi_dau():
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    n = len(teams_list)
    if n < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []
        
    generated_matches = []
    for i in range(n):
        for j in range(i + 1, n):
            generated_matches.append(f"{teams_list[i]} vs {teams_list[j]}")
            
    global match_schedule
    match_schedule = generated_matches
    
    for idx, match in enumerate(match_schedule, start=1):
        print(f"{idx}. {match}")
        
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
    return match_schedule

def tao_ma_tran_dau():
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
        
    for idx, match in enumerate(match_schedule, start=1):
        team1, team2 = match.split(' vs ')
        
        code1 = f"{team1[0:3]:X<3}"
        code2 = f"{team2[0:3]:X<3}"
        match_id = f"M{idx:02d}-{code1}-{code2}"
        
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def menu():
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Thuật toán thủ công)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == '1':
            nhap_danh_sach_doi()
        elif choice == '2':
            tao_lich_thi_dau()
        elif choice == '3':
            tao_ma_tran_dau()
        elif choice == '4':
            print("Đang đóng hệ thống... Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")

if __name__ == "__main__":
    menu()