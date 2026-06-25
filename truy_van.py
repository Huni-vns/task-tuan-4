import time
import mysql.connector
from cau_hinh_db import DB_CONFIG


def ket_noi():
    return mysql.connector.connect(**DB_CONFIG)


def top10_hoc_phi():
    conn = ket_noi()
    cursor = conn.cursor()

    bat_dau = time.time()
    cursor.execute("""
        SELECT msv, ho_ten, lop, hoc_phi
        FROM students
        ORDER BY hoc_phi DESC
        LIMIT 10
    """)
    ket_qua = cursor.fetchall()
    thoi_gian = time.time() - bat_dau

    print(f"Top 10 học phí cao nhất ({thoi_gian:.4f} giây):")
    for dong in ket_qua:
        print(f"  {dong[0]} | {dong[1]} | {dong[2]} | {dong[3]:,.0f} VNĐ")

    cursor.close()
    conn.close()
    return thoi_gian


def doanh_thu():
    conn = ket_noi()
    cursor = conn.cursor()

    bat_dau = time.time()
    cursor.execute("""
        SELECT
            SUM(hoc_phi)            AS tong_hoc_phi,
            SUM(hoc_bong)           AS tong_hoc_bong,
            SUM(hoc_phi - hoc_bong) AS doanh_thu
        FROM students
    """)
    ket_qua = cursor.fetchone()
    thoi_gian = time.time() - bat_dau

    print(f"\nDoanh thu nhà trường ({thoi_gian:.4f} giây):")
    print(f"  Tổng học phí : {ket_qua[0]:,.0f} VNĐ")
    print(f"  Tổng học bổng: {ket_qua[1]:,.0f} VNĐ")
    print(f"  Doanh thu    : {ket_qua[2]:,.0f} VNĐ")

    cursor.close()
    conn.close()
    return thoi_gian


def so_luong_theo_gioi_tinh():
    conn = ket_noi()
    cursor = conn.cursor()

    bat_dau = time.time()
    cursor.execute("""
        SELECT gioi_tinh, COUNT(*) AS so_luong
        FROM students
        GROUP BY gioi_tinh
    """)
    ket_qua = cursor.fetchall()
    thoi_gian = time.time() - bat_dau

    print(f"\nSố lượng theo giới tính ({thoi_gian:.4f} giây):")
    for dong in ket_qua:
        print(f"  {dong[0]}: {dong[1]:,} sinh viên")

    cursor.close()
    conn.close()
    return thoi_gian


if __name__ == "__main__":
    print("=" * 50)
    print("QUERY KHI ĐÃ CÓ INDEX")
    print("=" * 50)
    t1 = top10_hoc_phi()
    t2 = doanh_thu()
    t3 = so_luong_theo_gioi_tinh()
    print(f"\nTổng thời gian: {t1 + t2 + t3:.4f} giây")