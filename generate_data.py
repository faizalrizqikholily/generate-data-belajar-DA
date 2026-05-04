import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Katalog produk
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

def generate_random_date(start_year, end_year):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime('%Y-%m-%d')

data = []
for _ in range(1000):
    prod_name = random.choice(products)
    details = product_catalog[prod_name]
    tanggal = generate_random_date(2021, 2023)
    kategori = details["kategori"]
    harga = details["harga"]
    
    # Supaya tidak jadi float (1.0), gunakan string kosong jika data absen
    if random.random() < 0.1:
        jumlah = "" 
    else:
        jumlah = random.randint(1, 15)
        
    data.append([tanggal, prod_name, kategori, harga, jumlah])

# Buat DataFrame
df = pd.DataFrame(data, columns=['tanggal', 'produk', 'kategori', 'harga', 'jumlah'])

# Simpan ke CSV
df.to_csv('data_transaksi.csv', index=False)

print("Berhasil! Cek file 'data_transaksi.csv'. Kolom jumlah sekarang bersih dari koma.")