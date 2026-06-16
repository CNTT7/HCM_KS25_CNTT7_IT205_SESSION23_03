import os

def initialize_log_directory() -> None:
    """Chức năng 4: Tự động khởi tạo thư mục log và bẫy lỗi trùng lắp trùng thư mục."""
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    folder_name = "aviation_logs"
    
    # Bẫy 3: Kiểm tra sự tồn tại tránh văng lỗi FileExistsError
    if not os.path.exists(folder_name):
        print(f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(folder_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục '{folder_name}' đã tồn tại, bỏ qua bước khởi tạo.")