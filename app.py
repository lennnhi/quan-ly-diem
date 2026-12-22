
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Tạo dữ liệu
data = {"Họ Tên": ["Nguyễn Ngọc Ánh", "Lê Nguyễn Tấn Bảo", "Phạm Minh Châu", "Lê Văn Dũng", "Trần Thị Hồng Hạnh", "Bùi Văn Lâm", "Phan Đức Mạnh", "Lê Nguyễn Ngọc Nhi", "Nguyễn Văn Phong", "Lê Ngọc Trinh"],
        "Chuyên cần": [9, 10, 8, 10, 7, 5, 9, 8, 8, 6],
        "Giữa Kỳ": [8, 9, 6, 9, 6.5, 4, 9, 9.5, 7, 9],
        "Cuối Kỳ": [8, 9.5, 6, 9, 7, 4, 9, 10, 7, 9]}
df = pd.DataFrame(data)
# Tạo cột STT từ 1 đến 10
df.insert(0, "STT", range(1, 11))
# Tính điểm tổng kết
df["Tổng kết"] = (df["Chuyên cần"] * 0.2 + df["Giữa Kỳ"] * 0.3 + df["Cuối Kỳ"] * 0.5).round(2)
# Xếp loại sinh viên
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
# Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
# Hiển thị bảng điểm
st.dataframe(df, hide_index=True)
# Thống kê
st.subheader("Thống kê")
diem_tb = df["Tổng kết"].mean()
sv_cao = df.loc[df["Tổng kết"].idxmax()]
sv_thap = df.loc[df["Tổng kết"].idxmin()]
so_dat = (df["Tổng kết"] >= 5).sum()
st.write(f"**Điểm trung bình của lớp:** {diem_tb:.2f}")
st.write(f"**Điểm tổng kết cao nhất:** {sv_cao['Họ Tên']} ({sv_cao['Tổng kết']})")
st.write(f"**Điểm tổng kết thấp nhất:** {sv_thap['Họ Tên']} ({sv_thap['Tổng kết']})")
st.write(f"**Số sinh viên đạt:** {so_dat}/{len(df)}")
# Tra cứu từng sinh viên
st.subheader("Tra cứu từng sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Họ Tên"])
sv = df[df["Họ Tên"] == ten].iloc[0]
st.write(f"- Chuyên cần: {sv['Chuyên cần']:g}")
st.write(f"- Giữa kỳ: {sv['Giữa Kỳ']:g}")
st.write(f"- Cuối kỳ: {sv['Cuối Kỳ']:g}")
st.write(f"- Điểm tổng kết: {sv['Tổng kết']:g}")
st.write(f"- Xếp loại: {sv['Xếp loại']}")
# Trực quan hóa dữ liệu
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Họ Tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)
st.markdown("---")
st.caption("Người tạo: Lê Nguyễn Ngọc Nhi - MSSV: 042308009058")
