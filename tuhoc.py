import streamlit as st
import math

st.title("📏 Tính Chu Vi & Diện Tích Hình Học")

# --- Nhập dữ liệu ---
st.header("Hình chữ nhật")
dai = st.number_input("Chiều dài (cm):", min_value=0.0, format="%.2f")
rong = st.number_input("Chiều rộng (cm):", min_value=0.0, format="%.2f")

if st.button("Tính hình chữ nhật"):
    chu_vi_hcn = (dai + rong) * 2
    dien_tich_hcn = dai * rong
    st.success(f"Chu vi hình chữ nhật: {chu_vi_hcn:.2f} cm")
    st.success(f"Diện tích hình chữ nhật: {dien_tich_hcn:.2f} cm²")

# --- Hình tròn ---
st.header("Hình tròn")
bankinh = st.number_input("Bán kính (cm):", min_value=0.0, format="%.2f")

if st.button("Tính hình tròn"):
    chu_vi_tron = bankinh * 2 * math.pi
    dien_tich_tron = bankinh ** 2 * math.pi
    st.success(f"Chu vi hình tròn: {chu_vi_tron:.2f} cm")
    st.success(f"Diện tích hình tròn: {dien_tich_tron:.2f} cm²")

# --- Kiểm tra số chẵn lẻ ---
st.header("Kiểm tra số chẵn / lẻ")
n = st.number_input("Nhập một số nguyên:", step=1, format="%d")

if st.button("Kiểm tra chẵn lẻ"):
    if n % 2 == 0:
        st.info(f"Số {n} là **số chẵn** ✅")
    else:
        st.warning(f"Số {n} là **số lẻ** 🔹")

st.write("---")
st.caption("💡 Ứng dụng viết bằng Streamlit – tạo bởi Kirito")
