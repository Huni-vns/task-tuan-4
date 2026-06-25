import plotly.express as px
import pandas as pd
import mysql.connector
from cau_hinh_db import DB_CONFIG


def ket_noi():
    return mysql.connector.connect(**DB_CONFIG)


def ve_top10_hoc_phi():
    conn = ket_noi()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT msv, ho_ten, lop, hoc_phi
        FROM students
        ORDER BY hoc_phi DESC
        LIMIT 10
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    df = pd.DataFrame(data, columns=["msv", "ho_ten", "lop", "hoc_phi"])

    fig = px.bar(
        df,
        x="ho_ten",
        y="hoc_phi",
        color="lop",
        title="Top 10 sinh viên có học phí cao nhất",
        labels={"ho_ten": "Họ và tên", "hoc_phi": "Học phí (VNĐ)", "lop": "Lớp"},
        text="hoc_phi"
    )
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
    fig.update_layout(xaxis_tickangle=-30)
    fig.show()


if __name__ == "__main__":
    ve_top10_hoc_phi()