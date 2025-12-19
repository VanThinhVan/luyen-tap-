import asyncio
import asyncpg

# 1. Cấu hình kết nối
DB_CONFIG = {
    "user": "postgres",
    "password": "matkhaubimat",  # <--- Thay bằng mật khẩu thật của em
    "database": "postgres",
    "host": "127.0.0.1"
}

async def main():
    print("🔌 Đang kết nối tới Database...")
    conn = await asyncpg.connect(**DB_CONFIG)
    print("✅ Kết nối thành công!\n")

    try:
        # --- THAO TÁC 1: CREATE (Insert một Task mới cho Developer_A - user_id=1) ---
        print("--- 1. CREATE: Thêm Task mới ---")
        # Chú ý: Ta thêm cả 'title' và 'name' vì bảng của em có cả hai
        await conn.execute('''
            INSERT INTO tasks(title, name, status, user_id) 
            VALUES($1, $2, $3, $4)
        ''', 'Học AsyncIO', 'Bài tập CRUD', 'pending', 1) 
        
        await conn.execute('''
            INSERT INTO tasks(title, name, status, user_id) 
            VALUES($1, $2, $3, $4)
        ''', 'Dọn dẹp', 'Xóa Task rác', 'pending', 1)
        print("-> Đã thêm 2 tasks mới cho user_id = 1.\n")


        # --- THAO TÁC 2: READ (Lấy danh sách Task của User ID 1) ---
        print("--- 2. READ: Danh sách Task của user_id = 1 ---")
        # Lưu ý: Dùng 'task_id' thay vì 'id' theo đúng SQL của em
        rows = await conn.fetch('''
            SELECT task_id, title, name, status FROM tasks WHERE user_id = $1
        ''', 1)
        
        if not rows:
            print("   (Không có task nào)")
        for row in rows:
            print(f"   [ID: {row['task_id']}] Title: {row['title']} | Name: {row['name']} ({row['status']})")
        print("\n")


        # --- THAO TÁC 3: UPDATE (Đổi trạng thái từ 'pending' sang 'done') ---
        print("--- 3. UPDATE: Đổi Task 'Bài tập CRUD' sang 'done' ---")
        result = await conn.execute('''
            UPDATE tasks 
            SET status = 'done' 
            WHERE name = $1 AND status = 'pending'
        ''', 'Bài tập CRUD')
        print(f"-> Kết quả: {result}\n")


        # --- THAO TÁC 4: DELETE (Xóa Task rác) ---
        print("--- 4. DELETE: Xóa task có name là 'Xóa Task rác' ---")
        result = await conn.execute('''
            DELETE FROM tasks WHERE name = $1
        ''', 'Xóa Task rác')
        print(f"-> Kết quả: {result}\n")


        # --- KIỂM TRA LẠI KẾT QUẢ CUỐI CÙNG ---
        print("--- KẾT QUẢ CUỐI CÙNG ---")
        final_rows = await conn.fetch('SELECT * FROM tasks WHERE user_id = 1')
        for row in final_rows:
            print(f"   Còn lại: {row['title']} - {row['name']} -> {row['status']}")

    except Exception as e:
        print(f"❌ Có lỗi xảy ra: {e}")
    finally:
        await conn.close()
        print("\n🔒 Đã đóng kết nối.")

if __name__ == "__main__":
    asyncio.run(main())