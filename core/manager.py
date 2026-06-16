from datetime import datetime

def check_duplicate_id(flight_id: str, flight_list: list) -> bool:
    """Hàm trợ giúp kiểm tra trùng mã chuyến bay (Đã chuẩn hóa viết hoa, xóa khoảng trắng)."""
    cleaned_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == cleaned_id:
            return True
    return False

def add_new_flight(flight_list: list) -> None:
    """Chức năng 2: Tiếp nhận và bẫy lỗi khi thêm chuyến bay mới."""
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    raw_id = input("Nhập mã chuyến bay: ")
    # Bẫy 1: Kiểm tra trùng lặp mã chuyến bay
    if check_duplicate_id(raw_id, flight_list):
        print(f"🔴 Lỗi: Mã chuyến bay '{raw_id.strip().upper()}' đã tồn tại trên hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        if passengers < 0:
            print("🔴 Lỗi: Số lượng hành khách không thể là số âm!")
            return
            
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        # Bẫy 2: Kiểm tra định dạng ngày tháng đầu vào bằng strptime
        datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        
        duration_min = int(input("Nhập số phút bay: "))
        if duration_min <= 0:
            print("🔴 Lỗi: Thời gian bay phải lớn hơn 0 phút!")
            return

        # Thêm mới dữ liệu đã chuẩn hóa vào bộ nhớ tập trung
        new_flight = {
            "flight_id": raw_id.strip().upper(),
            "passengers": passengers,
            "depart_time": depart_time_str,
            "duration_min": duration_min
        }
        flight_list.append(new_flight)
        print(f">> Thêm chuyến bay {new_flight['flight_id']} thành công!")

    except ValueError:
        print("🔴 Sai định dạng thời gian hoặc dữ liệu số! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS.")