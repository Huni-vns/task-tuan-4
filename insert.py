import time
import mysql.connector
from cau_hinh_db import DB_CONFIG
from tao_dlieu import sinh_mot_ban_ghi

SO_LUONG_TEST = 50_000   # test trước với 50k, CHƯA chạy full 5 triệu


def insert_tung_dong(so_luong: int):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    sql = """
        INSERT INTO students (msv, ho_ten, lop, hoc_phi, gioi_tinh, ngay_nop, hoc_bong, ky_hoc)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    bat_dau = time.time()

    for i in range(1, so_luong + 1):
        record = sinh_mot_ban_ghi(i)
        cursor.execute(sql, record)
        conn.commit()          # commit ngay sau mỗi dòng -> đây là điểm gây chậm nhất

    ket_thuc = time.time()

    cursor.close()
    conn.close()

    thoi_gian = ket_thuc - bat_dau
    print(f"Insert {so_luong} bản ghi (truyền thống) mất: {thoi_gian:.2f} giây")
    return thoi_gian


if __name__ == "__main__":
    insert_tung_dong(SO_LUONG_TEST)