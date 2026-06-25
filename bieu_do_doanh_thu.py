import plotly.express as px
import pandas as pd
import mysql.connector
from cau_hinh_db import DB_CONFIG


def ket_noi():
    return mysql.connector.connect(**DB_CONFIG)


def ve_doanh_thu():
    conn = ket_noi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            SUM(hoc_phi)            AS tong_hoc_phi,
            SUM(hoc_bong)           AS tong_hoc_bong,
            SUM(hoc_phi - hoc_bong) AS doanh_thu
        FROM students
    """)
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    df = pd.DataFrame({
        "Loại": ["Tổng học phí", "Tổng học bổng", "Doanh thu"],
        "Giá trị (VNĐ)": [float(row[0]), float(row[1]), float(row[2])]
    })

    fig = px.bar(
        df,
        x="Loại",
        y="Giá trị (VNĐ)",
        title="Doanh thu nhà trường",
        color="Loại",
        text="Giá trị (VNĐ)"
    )
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
    fig.show()


if __name__ == "__main__":
    ve_doanh_thu()