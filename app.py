import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# Hiển thị tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Tạo dữ liệu 10 sinh viên (đầy đủ Họ và tên)
data = {
    'Họ tên': [
        'Nguyễn Văn An', 'Trần Thị Bình', 'Lê Hoàng Chi', 'Phạm Minh Dũng', 'Hoàng Thu Hà',
        'Vũ Ngọc Lan', 'Đặng Quốc Minh', 'Bùi Hải Nam', 'Đỗ Gia Phúc', 'Ngô Thùy Trang'
    ],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 7.5, 6.5, 8.5, 7.0, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    'Cuối kỳ': [7.8, 8.2, 6.5, 9.0, 7.2, 6.0, 8.8, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

# Xếp loại sinh viên
def xep_loai_sv(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai_sv)

# 1. Hiển thị bảng điểm của 10 sinh viên
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True, hide_index=True)

# 2. Hiển thị thống kê lớp học
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.write(f"**Sinh viên điểm cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat} sinh viên")
    st.write(f"**Sinh viên điểm thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 3. Danh sách xổ xuống (Selectbox) tra cứu sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
sv_duoc_chon = st.selectbox("Chọn sinh viên:", df['Họ tên'])

thong_tin = df[df['Họ tên'] == sv_duoc_chon].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin['Chuyên cần'])
c2.metric("Giữa kỳ", thong_tin['Giữa kỳ'])
c3.metric("Cuối kỳ", thong_tin['Cuối kỳ'])
c4.metric("Tổng kết", thong_tin['Tổng kết'])
c5.metric("Xếp loại", thong_tin['Xếp loại'])

# 4. Hiển thị biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(9, 4.5))
bars = ax.barh(df['Họ tên'], df['Tổng kết'], color='#4A90E2')
ax.invert_yaxis()
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Họ và tên sinh viên')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.15, bar.get_y() + bar.get_height()/2, f'{width}', va='center', fontsize=9)

plt.tight_layout()
st.pyplot(fig)

# 5. Thông tin người tạo ứng dụng ở cuối trang (cỡ chữ nhỏ)
st.markdown("---")
st.caption("Người thực hiện: Nguyễn Ngọc Huỳnh Hoa - MSSV: 082308002307")
