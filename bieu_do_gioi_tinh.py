import plotly.express as px
import pandas as pd
import mysql.connector
from cau_hinh_db import DB_CONFIG


def ket_noi():
    return mysql.connector.connect(**DB_CONFIG)


def ve_gioi_tinh():
    conn = ket_noi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT gioi_tinh, COUNT(*) AS so_luong
        FROM students
        GROUP BY gioi_tinh
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    df = pd.DataFrame(data, columns=["gioi_tinh", "so_luong"])

    fig = px.bar(
        df,
        x="gioi_tinh",
        y="so_luong",
        title="Số lượng sinh viên theo giới tính",
        color="gioi_tinh",
        text="so_luong",
        labels={"gioi_tinh": "Giới tính", "so_luong": "Số lượng"},
        color_discrete_map={"Nam": "#4C72B0", "Nu": "#DD8452"}
    )
    fig.update_traces(texttemplate="%{text:,}", textposition="outside")
    fig.show()


if __name__ == "__main__":
    ve_gioi_tinh()