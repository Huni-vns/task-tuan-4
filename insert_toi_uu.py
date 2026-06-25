import time
import mysql.connector
from cau_hinh_db import DB_CONFIG
from tao_dlieu import sinh_mot_ban_ghi

SO_LUONG_TEST = 50_000   # giữ nguyên 50k để so sánh công bằng với bản truyền thống
BATCH_SIZE = 5000        # mỗi lô gồm 5000 dòng, insert + commit 1 lần


def insert_toi_uu(so_luong: int, batch_size: int):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    sql = """
        INSERT INTO students (msv, ho_ten, lop, hoc_phi, gioi_tinh, ngay_nop, hoc_bong, ky_hoc)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    bat_dau = time.time()

    batch = []
    for i in range(1, so_luong + 1):
        record = sinh_mot_ban_ghi(i)
        batch.append(record)

        if len(batch) >= batch_size:
            cursor.executemany(sql, batch)   # gửi cả lô 5000 dòng 1 lần, thay vì từng dòng
            conn.commit()                     # commit 1 lần cho cả lô
            batch = []                        # reset, chuẩn bị lô tiếp theo

    # insert nốt phần dư (nếu so_luong không chia hết cho batch_size)
    if batch:
        cursor.executemany(sql, batch)
        conn.commit()

    ket_thuc = time.time()

    cursor.close()
    conn.close()

    thoi_gian = ket_thuc - bat_dau
    print(f"Insert {so_luong} bản ghi (tối ưu, 1 luồng) mất: {thoi_gian:.2f} giây")
    return thoi_gian


if __name__ == "__main__":
    insert_toi_uu(SO_LUONG_TEST, BATCH_SIZE)