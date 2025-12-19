# File: hack_demo_psycopg.py
import psycopg

# 1. Kết nối (Cú pháp kết nối vẫn y hệt)
# Lưu ý: context manager 'with' giúp tự động đóng kết nối khi xong
with psycopg.connect("postgresql://postgres:123456@localhost:5433/postgres") as conn:
    
    # 2. Nhập mật khẩu từ bàn phím
    user_pass = input("Mời nhập mật khẩu: ")

    # 3. LỖ HỔNG CHẾT NGƯỜI: Dùng f-string để ghép chuỗi trực tiếp
    # Hacker nhập: ' OR '1'='1
    # SQL thành: ... password = '' OR '1'='1'
    sql = f"SELECT * FROM users WHERE username = 'admin' AND password = '{user_pass}'"
    
    print(f"\n[DEBUG] SQL gửi đi: {sql}")

    # 4. Thực thi
    with conn.cursor() as cur:
        cur.execute(sql)
        result = cur.fetchone()
        
        if result:
            print("\n>>> BÙM! ĐĂNG NHẬP THÀNH CÔNG (Dù không biết mật khẩu) <<<")
        else:
            print("\n>>> Sai mật khẩu rồi!")