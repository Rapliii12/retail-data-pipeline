# 📊 Retail Sales Data Pipeline & Power BI Dashboard

## 📌 Project Overview
Proyek ini membangun Data Pipeline sederhana secara end-to-end, mulai dari pengolahan data transaksi penjualan (ETL), perancangan skema data (Star Schema), hingga pembuatan dashboard interaktif di Power BI.

---

## 🏗️ Architecture & Data Pipeline
Data diproses melalui alur berikut:
1. *Extract & Transform (Python/Pandas):* Membersihkan data kotor, menangani missing values, dan mengubah format tipe data.
2. *Data Modeling (SQL):* Memisahkan data mentah menjadi Fact Table (fact_transaksi) dan Dimension Tables (dim_produk, dim_pelanggan).
3. *Data Analysis (SQL):* Menjalankan query agregasi (GROUP BY, HAVING, JOIN, DENSE_RANK()) untuk menghitung omset dan tren transaksi.
4. *Visualization (Power BI):* Menyajikan hasil akhir ke dalam dashboard interaktif.

---

## ⭐️ Data Model (Star Schema)
- *Fact Table:* transaksi_penjualan (transaction_id, id_pelanggan, id_produk, total_belanja)
- *Dimension Tables:*
  - dim_produk (id_produk, kategori_produk)
  - dim_pelanggan (id_pelanggan, kategori_usia)

---

## 📈 Power BI Dashboard
![Dashboard Preview]( link_foto_dashboard_kamu.png )

### Key Insights:
- *Total Omset:* 30M dari total 30 transaksi.
- *Kategori Terlaris:* Produk Elektronik menyumbang omset tertinggi (14M), disusul Makanan & Minuman (11M) dan Pakaian (5M).
- *Demografi Pembeli:* Didominasi oleh kelompok usia Dewasa (46.67%) dan Gen Z (40%).

---

## 🛠️ Tools Used
- *SQL (PostgreSQL/MySQL/SQLite):* Data Warehousing & Querying
- *Python (Pandas):* Data Cleaning & ETL
- *Power BI:* Data Visualization & Interactive Dashboard
- *Git & GitHub:* Version Control & Documentation
