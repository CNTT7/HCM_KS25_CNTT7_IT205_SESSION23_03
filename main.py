from core.logistics import display_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_flight_eta
from utils.file_helper import initialize_log_directory

def main():
    # Database cục bộ lưu trữ danh sách các chuyến bay ban đầu
    flights = [
        {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
        {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
    ]

    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        try:
            # Bẫy 4: Bắt các ký tự lạ, chữ cái nhập vào menu điều hướng
            choice = int(input("Nhập lựa chọn của bạn (1-5): "))
            
            if choice == 1:
                display_logistics(flights)
            elif choice == 2:
                add_new_flight(flights)
            elif choice == 3:
                calculate_flight_eta(flights)
            elif choice == 4:
                initialize_log_directory()
            elif choice == 5:
                print("\nCảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            else:
                print("⚠️ Lựa chọn không hợp lệ! Vui lòng nhập một số từ vị trí 1 đến 5.")
                
        except ValueError:
            print("🔴 Lỗi: Giá trị nhập vào phải là số nguyên! Vui lòng thao tác lại.")

if __name__ == "__main__":
    main()