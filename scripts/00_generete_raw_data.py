import os

def generate_csv():
    # Membuat folder 'data' jika belum ada
    os.makedirs('data', exist_ok=True)
    
    csv_path = os.path.join('data', 'raw_transaksi.csv')
    raw_data = """Transaction_ID,Customer_ID,Product_ID,Kategori_Produk,Kategori_Usia,Total_Belanja,Tanggal_Transaksi
TRX001,CUST01,PRD01,Elektronik,Gen Z (<25),12000000,2026-07-01
TRX002,CUST02,PRD02,Makanan & Minuman,Dewasa (25-40),250000,2026-07-02
TRX003,CUST03,PRD03,Pakaian,Dewasa (25-40),450000,2026-07-03
TRX004,CUST01,PRD04,Elektronik,Gen Z (<25),3500000,2026-07-04
TRX005,CUST04,PRD02,Makanan & Minuman,Senior (>40),1200000,2026-07-05
TRX006,CUST05,PRD05,Pakaian,Gen Z (<25),850000,2026-07-06
TRX007,CUST02,PRD01,Elektronik,Dewasa (25-40),15000000,2026-07-07
TRX008,CUST06,PRD03,Pakaian,Senior (>40),300000,2026-07-08
TRX009,CUST07,PRD02,Makanan & Minuman,Gen Z (<25),150000,2026-07-09
TRX010,CUST03,PRD04,Elektronik,Dewasa (25-40),5000000,2026-07-10
TRX011,CUST08,PRD05,Pakaian,Dewasa (25-40),650000,2026-07-11
TRX012,CUST09,PRD02,Makanan & Minuman,Gen Z (<25),400000,2026-07-12
TRX013,CUST10,PRD01,Elektronik,Senior (>40),8500000,2026-07-13
TRX014,CUST04,PRD03,Pakaian,Senior (>40),200000,2026-07-14
TRX015,CUST05,PRD04,Elektronik,Gen Z (<25),2800000,2026-07-15
TRX016,CUST01,PRD02,Makanan & Minuman,Gen Z (<25),600000,2026-07-16
TRX017,CUST07,PRD05,Pakaian,Gen Z (<25),950000,2026-07-17
TRX018,CUST02,PRD04,Elektronik,Dewasa (25-40),4200000,2026-07-18
TRX019,CUST06,PRD02,Makanan & Minuman,Senior (>40),350000,2026-07-19
TRX020,CUST08,PRD01,Elektronik,Dewasa (25-40),11000000,2026-07-20"""

    with open(csv_path, 'w') as f:
        f.write(raw_data)
    print("✅ Success: 'data/raw_transaksi.csv' berhasil dibuat!")

if __name__ == '__main__':
    generate_csv()