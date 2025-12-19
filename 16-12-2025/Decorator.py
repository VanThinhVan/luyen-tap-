import time  # Mượn cái đồng hồ của Python

# --- PHẦN DECORATOR (ÔNG TRỌNG TÀI) ---
def do_thoi_gian(func):
    def vo_boc():
        # 1. Bấm giờ bắt đầu (lấy thời gian hiện tại)
        bat_dau = time.time()
        
        # 2. Cho hàm chính chạy
        func() 
        
        # 3. Bấm giờ kết thúc
        ket_thuc = time.time()
        
        # 4. Tính toán: Cuối - Đầu = Thời gian chạy
        tong_thoi_gian = ket_thuc - bat_dau
        print(f"Hàm '{func.__name__}' chạy mất: {tong_thoi_gian} giây")
        
    return vo_boc

# --- ÁP DỤNG (VẬN ĐỘNG VIÊN) ---

@do_thoi_gian
def luoc_trung():
    print("--> Bắt đầu luộc trứng...")
    time.sleep(2)  # Giả vờ ngủ 2 giây (mô phỏng việc đang luộc)
    print("--> Trứng đã chín!")

@do_thoi_gian
def pha_mi_tom():
    print("--> Đang pha mì...")
    # Hàm này chạy nhanh, không ngủ
    print("--> Mì xong rồi!")

# --- CHẠY THỬ ---
luoc_trung()
print("----------------")
pha_mi_tom()