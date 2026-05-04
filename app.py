import streamlit as st
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import plotly.express as px

# Konfigurasi Halaman
st.set_page_config(page_title="Generator Data Transaksi", layout="wide")

# 1. Fungsi Generate Data
def generate_data(n_rows=1000):
    product_catalog = {
        "Laptop": {"kategori": "Elektronik", "harga": 15000000},
        "Mouse": {"kategori": "Elektronik", "harga": 200000},
        "Keyboard": {"kategori": "Elektronik", "harga": 500000},
        "Meja Kerja": {"kategori": "Furniture", "harga": 1200000},
        "Kursi Kantor": {"kategori": "Furniture", "harga": 850000},
        "Buku Tulis": {"kategori": "Alat Tulis", "harga": 15000},
        "Pulpen": {"kategori": "Alat Tulis", "harga": 5000},
        "Kemeja": {"kategori": "Pakaian", "harga": 250000},
        "Celana Jeans": {"kategori": "Pakaian", "harga": 400000},
        "Susu UHT": {"kategori": "Kebutuhan Pokok", "harga": 20000},
        "Beras 5kg": {"kategori": "Kebutuhan Pokok", "harga": 75000},
    }
    
    products = list(product_catalog.keys())
    data = []
    
    for _ in range(n_rows):
        prod_name = random.choice(products)
        details = product_catalog[prod_name]
        
        # Generate tanggal
        start = datetime(2021, 1, 1)
        end = datetime(2023, 12, 31)
        random_days = random.randint(0, (end - start).days)
        tanggal = (start + timedelta(days=random_days))
        
        kategori = details["kategori"]
        harga = details["harga"]
        
        # Handling missing value (10% peluang kosong)
        if random.random() < 0.1:
            jumlah = np.nan 
        else:
            jumlah = random.randint(1, 15)
            
        data.append([tanggal, prod_name, kategori, harga, jumlah])

    df = pd.DataFrame(data, columns=['Tanggal', 'Produk', 'Kategori', 'Harga', 'Jumlah'])
    return df

# 2. UI
st.title("📊 Data Transaction Dashboard")
st.write("Aplikasi ini men-generate data transaksi acak dan menampilkan analisis sederhananya.")

# Sidebar untuk kontrol
st.sidebar.header("Pengaturan Data")
num_rows = st.sidebar.slider("Jumlah Baris Data", 100, 5000, 1000)

if st.sidebar.button("Generate Data Baru"):
    df = generate_data(num_rows)
    st.session_state['df'] = df
else:
    if 'df' not in st.session_state:
        st.session_state['df'] = generate_data(num_rows)

df = st.session_state['df']

# 3. Menampilkan Metrik Utama
col1, col2, col3 = st.columns(3)
total_sales = (df['Harga'] * df['Jumlah'].fillna(0)).sum()
total_items = df['Jumlah'].sum()
avg_price = df['Harga'].mean()

col1.metric("Total Omzet", f"Rp {total_sales:,.0f}")
col2.metric("Total Produk Terjual", f"{total_items:,.0f} Pcs")
col3.metric("Rata-rata Harga", f"Rp {avg_price:,.0f}")

# 4. Visualisasi
st.subheader("Tren Penjualan per Kategori")
# Hitung total per kategori
df_cat = df.groupby('Kategori').agg({'Jumlah': 'sum'}).reset_index()
fig = px.bar(df_cat, x='Kategori', y='Jumlah', color='Kategori', title="Volume Penjualan Berdasarkan Kategori")
st.plotly_chart(fig, use_container_width=True)

# 5. Tabel Data
st.subheader("Raw Data (Preview)")
# Format tampilan jumlah agar tidak ada .0 (koma) jika ingin ditampilkan di tabel
st.dataframe(df.style.format({"Harga": "{:,.0f}", "Jumlah": "{:.0f}"}, na_rep="-"), use_container_width=True)

# 6. Fitur Download
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Download Data CSV",
    data=csv,
    file_name='data_transaksi.csv',
    mime='text/csv',
)