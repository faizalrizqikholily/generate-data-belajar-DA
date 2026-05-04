# 📊 Data Generator & Dashboard Transaksi

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

Aplikasi web interaktif berbasis **Streamlit** untuk menghasilkan (*generate*) data transaksi secara acak dan langsung menampilkan analisis sederhana dalam bentuk metrik dan visualisasi. Cocok untuk kebutuhan pembelajaran, simulasi data, maupun testing dashboard analitik.

---

## 🔗 Live Demo

- 🚀 **Coba Aplikasi di sini:**  
  https://generate-data-belajar-da-9ybp4njxabdmqtra27bkks.streamlit.app/

💡 Gunakan aplikasi ini untuk generate data dummy, lalu bisa digunakan untuk analisis lebih lanjut atau diintegrasikan ke dashboard lain.

---

## ✨ Fitur Utama

- 🎲 **Generate Data Otomatis**  
  Membuat data transaksi acak dengan berbagai kategori dan produk.

- 🎛️ **Kontrol Jumlah Data**  
  Atur jumlah baris data (100 – 5000) langsung dari sidebar.

- 🔄 **Regenerate Data**  
  Klik tombol untuk menghasilkan dataset baru secara instan.

- 📊 **Metrik Bisnis Otomatis**  
  - Total omzet  
  - Total produk terjual  
  - Rata-rata harga  

- 📈 **Visualisasi Interaktif**  
  Bar chart untuk melihat distribusi penjualan per kategori.

- 📋 **Preview Data**  
  Menampilkan tabel data lengkap dengan formatting yang rapi.

- 📥 **Export CSV**  
  Download dataset hasil generate dalam format CSV.

---

## 📂 Struktur Direktori

    📁 generate-data/
    │
    ├── app.py           # File utama Streamlit (generator & dashboard)
    ├── requirements.txt # Daftar dependencies
    └── README.md        # Dokumentasi proyek

---

## 🚀 Cara Menjalankan Proyek

### 1. Persiapan Lingkungan
Pastikan sudah menginstal Python versi **3.8+**.

### 2. Clone Repository

    git clone https://github.com/faizalrizqikholily/generate-data-belajar-da.git
    cd generate-data-belajar-da

### 3. Install Dependencies

    pip install -r requirements.txt

### 4. Jalankan Aplikasi

    streamlit run app.py

### 5. Akses di Browser

    http://localhost:8501

---

## 📦 Requirements

Berikut isi file `requirements.txt`:

    streamlit
    pandas
    numpy
    plotly

---

## 🧠 Cara Kerja Aplikasi

- Data dibuat secara acak menggunakan:
  - `random` → memilih produk & jumlah
  - `datetime` → generate tanggal transaksi
  - `numpy` → simulasi missing value (NaN)

- Dataset berisi:
  - Tanggal transaksi
  - Nama produk
  - Kategori
  - Harga
  - Jumlah terjual

- Sistem juga mensimulasikan:
  - Missing value (~10%) untuk skenario real-world data

---

## 📝 Struktur Data

| Kolom     | Deskripsi |
|----------|----------|
| `Tanggal` | Tanggal transaksi |
| `Produk`  | Nama produk |
| `Kategori`| Kategori produk |
| `Harga`   | Harga per item |
| `Jumlah`  | Jumlah terjual (bisa kosong / NaN) |

---

## 🎯 Tujuan Proyek

- Membantu simulasi data transaksi untuk kebutuhan analisis
- Mendukung proses belajar Data Analysis & Data Visualization
- Menjadi data source untuk dashboard lain (seperti Business Intel Dashboard)

---

## 📌 Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly

---

## 🔗 Integrasi

Dataset dari aplikasi ini bisa digunakan untuk:
- Dashboard analisis penjualan
- Latihan EDA (Exploratory Data Analysis)
- Testing pipeline data

---

## 🙌 Kontribusi

Feel free untuk fork, improve, atau mengembangkan fitur tambahan 🚀

---

## 📬 Contact

Jika ingin berdiskusi, kolaborasi, atau memberikan feedback:

- 👤 **Faizal Rizqi Kholily**
- 💼 LinkedIn: https://www.linkedin.com/in/faizalrizqikholily/
- 📧 Email: faizalrzqkh@gmail.com

Terbuka untuk peluang kerja, freelance, maupun project kolaborasi 🚀