import math

def display_logistics(flight_list: list) -> None:
    """Chức năng 1: Duyệt danh sách chuyến bay và tính số thùng nước dự phòng."""
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("Hiện chưa có chuyến bay nào trong hệ thống.")
        return
        
    for index, flight in enumerate(flight_list, start=1):
        # Cứ 10 hành khách thì cần 1 thùng nước khoáng dự phòng (Làm tròn lên)
        water_boxes = math.ceil(flight["passengers"] / 10)
        print(f"{index}. Mã: {flight['flight_id']} | "
              f"Khởi hành: {flight['depart_time']} | "
              f"Số khách: {flight['passengers']:<3} | "
              f"Dự phòng: {water_boxes} thùng nước.")