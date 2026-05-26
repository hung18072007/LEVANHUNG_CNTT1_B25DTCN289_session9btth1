branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    user_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match user_input:
        case "1":
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print("Tên Cơ Sở | Doanh Thu | Trạng Thái")
            
            for i in range(len(branch_names)):
                if target_achieved[i] == True:
                    status_str = "Đạt"
                else:
                    status_str = "Không Đạt"
                print(f"{branch_names[i]} | {daily_revenues[i]} | {status_str}")
                
            total_revenue = sum(daily_revenues)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_revenue} VND")
            
        case "2":
            print("\n--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            
            max_val = daily_revenues[0]
            max_index = 0
            
            min_val = daily_revenues[0]
            min_index = 0
            
            for index, value in enumerate(daily_revenues):
                if value > max_val:
                    max_val = value
                    max_index = index
                if value < min_val:
                    min_val = value
                    min_index = index
                    
            print(f"- Cơ sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_val} VND)")
            print(f"- Cơ sở có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_val} VND)")
            
        case "3":
            print("\n--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            failed_branches = []
            
            for i in range(len(target_achieved)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])
                    
            print(failed_branches)
            
        case "4":
            print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
            
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")