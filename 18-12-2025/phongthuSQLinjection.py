# File: secure_login.py
import psycopg

with psycopg.connect("postgresql://postgres:123456@localhost:5433/postgres") as conn:
    user_pass = input("Mời nhập mật khẩu (Thử hack xem): ")

    # 1. KHÔNG ghép chuỗi ở đây. Dùng %s làm "ghế giữ chỗ"
    sql = "SELECT * FROM users WHERE username = 'admin' AND password = %s"

    print(f"\n[DEBUG] SQL template: {sql}")

    with conn.cursor() as cur:
        # 2. Truyền dữ liệu riêng biệt qua tham số thứ 2 (tuple)
        # Psycopg sẽ tự động xử lý, biến ' OR '1'='1 thành văn bản vô hại
        cur.execute(sql, (user_pass,)) 
        
        result = cur.fetchone()
        
        if result:
            print("\n>>> Đăng nhập thành công! (Bạn phải nhập đúng pass thật mới ra dòng này)")
        else:
            print("\n>>> THẤT BẠI! Hacker không thể vượt qua cửa này.")