# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Zara Data Visualization", layout="wide")
st.title("🛍️ Zara Fashion Sales Dashboard")

# Upload file CSV
uploaded_file = st.file_uploader("📤 Tải lên file Zara (.csv)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, sep=';')

    st.subheader("🔍 Xem trước dữ liệu")
    st.dataframe(df.head())

    st.subheader("📊 Biểu đồ trực quan hóa dữ liệu")

    # Biểu đồ 1: Top 10 Product Categories
    st.markdown("### 1. 🏷️ Top 10 danh mục sản phẩm phổ biến")
    fig1, ax1 = plt.subplots(figsize=(10, 4))
    df['Product Category'].value_counts().head(10).plot(kind='bar', ax=ax1)
    ax1.set_ylabel("Số lượng")
    ax1.set_xlabel("Danh mục sản phẩm")
    st.pyplot(fig1)

    # Biểu đồ 2: Phân bố Promotion
    st.markdown("### 2. 🎁 Tỉ lệ khuyến mãi (Promotion)")
    fig2, ax2 = plt.subplots()
    df['Promotion'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=ax2)
    ax2.set_ylabel('')
    st.pyplot(fig2)

    # Biểu đồ 3: Phân loại theo section (MAN, WOMAN)
    st.markdown("### 3. 👤 Phân loại người mua (Section)")
    fig3, ax3 = plt.subplots()
    df['section'].value_counts().plot(kind='bar', ax=ax3)
    ax3.set_ylabel("Số lượng")
    st.pyplot(fig3)

    # Biểu đồ 4: Phân bố giá (Price distribution)
    st.markdown("### 4. 💵 Phân bố giá sản phẩm")
    fig4, ax4 = plt.subplots()
    sns.histplot(df['price'], kde=True, ax=ax4, color='orange')
    st.pyplot(fig4)

    # Biểu đồ 5: Doanh số theo vị trí trưng bày
    st.markdown("### 5. 🏬 Doanh số theo vị trí trưng bày")
    fig5, ax5 = plt.subplots()
    df.groupby('Product Position')['Sales Volume'].mean().plot(kind='bar', ax=ax5, color='green')
    ax5.set_ylabel("Doanh số trung bình")
    st.pyplot(fig5)
