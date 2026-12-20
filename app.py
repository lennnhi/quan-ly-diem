import streamlit as st
import pandas as pd
data = {"Họ Tên": ["Ánh", "Bảo", "Châu", "Dũng", "Hạnh",
               "Lâm", "Mạnh", "Nhi", "Phong", "Trinh"],
        "Chuyên cần": [9, 10, 8, 10, 7, 5, 9, 8, 8, 6],
        "Giữa Kỳ": [8, 9, 6, 9, 6.5, 4, 9, 9.5, 7, 9],
        "Cuối Kỳ": [8, 9.5, 6, 9, 7, 4, 9, 10, 7, 9],}
df = pd.DataFrame(data)
df["Tổng kết"] = (df["Chuyên cần"] * 0.2
                  + df["Giữa Kỳ"] * 0.3
                  + df["Cuối Kỳ"] * 0.5).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.dataframe(df)
