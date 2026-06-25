import random
from datetime import date, timedelta

# Danh sách giá trị cố định để random chọn
DANH_SACH_LOP = [f"CNTT{i}" for i in range(1, 21)]  # CNTT1 -> CNTT20
DANH_SACH_KY_HOC = ["2021A", "2021B", "2022A", "2022B", "2023A", "2023B", "2024A", "2024B"]
GIOI_TINH = ["Nam", "Nu"]

HO = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương","Đỗ"]
TEN_DEM_NAM = ["Văn", "Hữu", "Đức", "Thành", "Công", "Quang", "Minh", "Anh"]
TEN_DEM_NU = ["Thị", "Ngọc", "Thu", "Phương", "Thanh", "Kim", "Hồng", "Mỹ"]
TEN = ["An", "Bình", "Cường", "Dũng", "Em", "Giang", "Hà", "Hùng", "Khoa", "Lan",
       "Linh", "Mai", "Nam", "Nga", "Phúc", "Quân", "Sơn", "Thảo", "Trang", "Tuấn",
       "Vy", "Yến", "Đạt", "Hiếu", "Long", "Ngân", "Tâm", "Trinh", "Vũ", "Xuân"]


def random_ngay_nop():
    """Sinh ngày nộp ngẫu nhiên trong khoảng 2021-01-01 đến 2024-12-31"""
    start = date(2021, 1, 1)
    end = date(2024, 12, 31)
    delta_days = (end - start).days
    random_days = random.randint(0, delta_days)
    return start + timedelta(days=random_days)


def sinh_ho_ten(gioi_tinh: str):
    ho = random.choice(HO)
    ten_dem = random.choice(TEN_DEM_NAM) if gioi_tinh == "Nam" else random.choice(TEN_DEM_NU)
    ten = random.choice(TEN)
    return f"{ho} {ten_dem} {ten}"


def sinh_mot_ban_ghi(index: int):
    """Sinh 1 bản ghi sinh viên hoàn chỉnh (8 trường, đúng thứ tự đề bài)"""
    msv = f"SV{index:07d}"
    gioi_tinh = random.choice(GIOI_TINH)
    ho_ten = sinh_ho_ten(gioi_tinh)
    lop = random.choice(DANH_SACH_LOP)
    hoc_phi = round(random.uniform(3_000_000, 20_000_000), -3)
    ngay_nop = random_ngay_nop()
    hoc_bong = round(random.choice([0, 0, 0, 500_000, 1_000_000, 2_000_000]), -3)
    ky_hoc = random.choice(DANH_SACH_KY_HOC)

    return (msv, ho_ten, lop, hoc_phi, gioi_tinh, ngay_nop, hoc_bong, ky_hoc)


if __name__ == "__main__":
    # Test thử sinh 5 bản ghi để kiểm tra format đúng chưa
    for i in range(1, 6):
        record = sinh_mot_ban_ghi(i)
        print(record)