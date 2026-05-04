# 📊 Data Transaksi Generator

Project ini digunakan untuk membuat dataset dummy transaksi penjualan dalam format CSV menggunakan Python. Dataset ini cocok untuk kebutuhan analisis data, dashboard, atau latihan data science.

---

## 📁 Deskripsi

Script ini akan menghasilkan **1000 data transaksi acak** dengan informasi berikut:

- Tanggal transaksi (2021–2023)
- Nama produk
- Kategori produk
- Harga produk
- Jumlah pembelian (dengan kemungkinan data kosong)

Data akan disimpan dalam file:

```
data_transaksi.csv
```

---

## 🛒 Katalog Produk

Dataset menggunakan beberapa kategori produk:

- Elektronik (Laptop, Mouse, Keyboard)
- Furniture (Meja Kerja, Kursi Kantor)
- Alat Tulis (Buku Tulis, Pulpen)
- Pakaian (Kemeja, Celana Jeans)
- Kebutuhan Pokok (Susu UHT, Beras 5kg)

---

## ⚙️ Cara Menjalankan

### 1. Install Dependency

Pastikan Python sudah terinstall, lalu install library berikut:

```bash
pip install pandas numpy streamlit plotly
```

### 2. Jalankan Script (CLI Only)

```bash
python nama_file.py
```

> Ganti `nama_file.py` dengan nama file Python kamu.

---

### 3. Jalankan Script (Dashboard Streamlit)

```bash
streamlit run app.py
```


## 📄 Output

Setelah dijalankan, akan muncul file:

```
data_transaksi.csv
```

Contoh isi:

| tanggal     | produk       | kategori         | harga    | jumlah |
|------------|-------------|------------------|----------|--------|
| 2022-03-15 | Laptop      | Elektronik       | 15000000 | 2      |
| 2021-11-02 | Pulpen      | Alat Tulis       | 5000     |        |
| 2023-07-20 | Kursi Kantor| Furniture        | 850000   | 5      |

---

## ⚠️ Catatan

- Kolom `jumlah` bisa berisi nilai kosong (`""`) untuk mensimulasikan data missing.
- Tidak menggunakan nilai float seperti `1.0`, sehingga lebih bersih untuk analisis.
- Data bersifat acak, jadi setiap run akan menghasilkan dataset berbeda.

---

## 🚀 Use Case

Dataset ini bisa digunakan untuk:

- Data Analysis (EDA)
- Dashboard (Streamlit / Power BI / Tableau)
- Machine Learning (forecasting, clustering)
- Latihan cleaning data

---

## 📌 Struktur Project

```
.
├── nama_file.py
├── data_transaksi.csv
└── README.md
```

---

## ✨ Author

Dibuat untuk kebutuhan simulasi dan pembelajaran data analytics.