import pandas as pd
import sqlite3
import os

def run_etl():
    csv_path = os.path.join('data', 'raw_transaksi.csv')
    db_path = os.path.join('data', 'clean_retail_data.db')

    if not os.path.exists(csv_path):
        print("❌ Error: File 'raw_transaksi.csv' belum ada. Jalankan 00_generate_raw_data.py dulu!")
        return

    print("1. Membaca data mentah...")
    df_raw = pd.read_csv(csv_path)

    print("2. Cleaning & Transformation...")
    df_raw['Total_Belanja'] = df_raw['Total_Belanja'].fillna(0).astype(int)
    df_raw['Tanggal_Transaksi'] = pd.to_datetime(df_raw['Tanggal_Transaksi'])

    # Pemisahan Star Schema (Fact & Dimension Tables)
    dim_pelanggan = df_raw[['Customer_ID', 'Kategori_Usia']].drop_duplicates().reset_index(drop=True)
    dim_produk = df_raw[['Product_ID', 'Kategori_Produk']].drop_duplicates().reset_index(drop=True)
    fact_transaksi = df_raw[['Transaction_ID', 'Customer_ID', 'Product_ID', 'Total_Belanja', 'Tanggal_Transaksi']]

    print("3. Loading ke SQLite Database...")
    conn = sqlite3.connect(db_path)
    
    dim_pelanggan.to_sql('dim_pelanggan', conn, if_exists='replace', index=False)
    dim_produk.to_sql('dim_produk', conn, if_exists='replace', index=False)
    fact_transaksi.to_sql('fact_transaksi', conn, if_exists='replace', index=False)
    
    conn.close()
    print("✨ ETL Selesai! Database 'data/clean_retail_data.db' berhasil dibuat.")

if __name__ == '__main__':
    run_etl()