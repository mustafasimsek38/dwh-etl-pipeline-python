# Python ile Uçtan Uca DWH ETL Pipeline

Bu proje, kaynak sistemlerdeki ham verilerin Python (`Pandas`) kullanılarak otomatik olarak çekilmesi, iş kurallarına göre dönüştürülmesi ve Veri Ambarı (DWH) içerisindeki **Fact** tablosuna yüklenmesi sürecini (ETL) otomatize eder.

## 🛠️ Mimari ve İşleyiş (ETL Aşamaları)
1. **Extract (Çekme):** Kaynak sistemlerden (CSV, API veya OLTP Veritabanı) ham veriler pandas DataFrame yapısına alınır.
2. **Transform (Dönüştürme):** Veri temizleme işlemleri yapılır, `toplam_tutar` ve `net_kazanc` gibi analitik metrikler hesaplanır ve DWH standartlarına uygun **Surrogate Key** eşleştirmeleri yapılır.
3. **Load (Yükleme):** Hazırlanan temiz veri, hedef Veri Ambarındaki `fact_satislar` tablosuna performanslı bir şekilde basılır.

## 🧰 Teknolojiler
- **Python 3**
- **Pandas** (Veri manipülasyonu ve transformasyon)
- **SQL / SQLite** (DWH Hedef Veritabanı)
