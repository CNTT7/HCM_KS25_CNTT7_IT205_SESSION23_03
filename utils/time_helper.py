from datetime import datetime, timedelta

def calculate_flight_eta(flight_list: list) -> None:
    """Chức năng 3: Tính toán thời gian hạ cánh dự kiến (ETA)."""
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break
            
    if not target_flight:
        print(f"❌ Không tìm thấy chuyến bay có mã '{search_id}' trong hệ thống.")
        return

    # Chuyển đổi chuỗi ngày tháng sang object datetime
    depart_datetime = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    # Sử dụng timedelta để cộng dồn số phút bay
    eta_datetime = depart_datetime + timedelta(minutes=target_flight["duration_min"])

    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_datetime.strftime('%Y-%m-%d %H:%M:%S')}")