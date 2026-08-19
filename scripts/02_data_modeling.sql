-- 1. Agregasi Omset per Kategori Produk
SELECT 
    p.Kategori_Produk,
    COUNT(f.Transaction_ID) AS Total_Transaksi,
    SUM(f.Total_Belanja) AS Total_Omset
FROM fact_transaksi f
JOIN dim_produk p ON f.Product_ID = p.Product_ID
GROUP BY p.Kategori_Produk
ORDER BY Total_Omset DESC;

-- 2. Ranking Nilai Transaksi per Kategori (Window Function)
SELECT 
    f.Transaction_ID,
    p.Kategori_Produk,
    f.Total_Belanja,
    DENSE_RANK() OVER(
        PARTITION BY p.Kategori_Produk 
        ORDER BY f.Total_Belanja DESC
    ) AS Ranking_Omset
FROM fact_transaksi f
JOIN dim_produk p ON f.Product_ID = p.Product_ID;