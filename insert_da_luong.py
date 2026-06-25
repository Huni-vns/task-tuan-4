import time
import mysql.connector
from concurrent.futures import ThreadPoolExecutor
from cau_hinh_db import DB_CONFIG
from tao_dlieu import sinh_mot_ban_ghi

SO_LUONG_TEST = 5_000_000
BATCH_SIZE = 5000
SO_LUONG_THREAD = 4   # số luồng chạy song song


def insert_mot_doan(start_index: int, end_index: int):
    """
    Mỗi thread sẽ chạy hàm này độc lập.
    start_index, end_index: khoảng MSV mà thread này phụ trách sinh + insert.
    """
    conn = mysql.connector.connect(**DB_CONFIG)   # MỖI THREAD TỰ MỞ CONNECTION RIÊNG
    cursor = conn.cursor()

    sql = """
        INSERT INTO students (msv, ho_ten, lop, hoc_phi, gioi_tinh, ngay_nop, hoc_bong, ky_hoc)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    batch = []
    for i in range(start_index, end_index + 1):
        record = sinh_mot_ban_ghi(i)
        batch.append(record)

        if len(batch) >= BATCH_SIZE:
            cursor.executemany(sql, batch)
            conn.commit()
            batch = []

    if batch:
        cursor.executemany(sql, batch)
        conn.commit()

    cursor.close()
    conn.close()


def insert_da_luong(so_luong: int, so_thread: int):
    bat_dau = time.time()
    # Chia công việc thành các đoạn bằng nhau cho từng thread
    so_dong_moi_thread = so_luong // so_thread
    cac_doan = []
    for t in range(so_thread):
        start = t * so_dong_moi_thread + 1
        end = (t + 1) * so_dong_moi_thread if t < so_thread - 1 else so_luong
        cac_doan.append((start, end))

    # Chạy song song bằng ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=so_thread) as executor:
        futures = [executor.submit(insert_mot_doan, start, end) for start, end in cac_doan]
        for f in futures:
            f.result()   # đợi tất cả thread chạy xong

    ket_thuc = time.time()
    thoi_gian = ket_thuc - bat_dau
    print(f"Insert {so_luong} bản ghi ({so_thread} luồng, batch) mất: {thoi_gian:.2f} giây")
    return thoi_gian


if __name__ == "__main__":
    insert_da_luong(SO_LUONG_TEST, SO_LUONG_THREAD)