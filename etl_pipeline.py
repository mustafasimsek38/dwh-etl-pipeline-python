import pandas as pd
import sqlite3
from datetime import datetime

print("=== ETL Süreci Başlatıldı ===")

# ==========================================
# 1. STEP: EXTRACT (Veri Çekme)
# ==========================================
# Senaryo: Operasyonel sistemden gelen ham satış verisi (CSV) okunuyor.
def extract_data():
    print("[Extract] Ham veriler kaynak sistemden okunuyor...")
    # Örnek simüle edilmiş veri seti
    raw_data = {
        'siparis_no': ['SP001', 'SP002', 'SP003'],
        'musteri_id': [101, 102, 101],
        'urun_id': [501, 502, 503],
        'satis_adedi': [2, 1, 5],
        'birim_fiyat': [150.00, 300.00, 45.00],
        'indirim_tutari': [10.00, 0.00, 5.00],
        'siparis_tarihi': ['2026-07-01', '2026-07-02', '2026-07-02']
    }
    df = pd.DataFrame(raw_data)
    return df

# ==========================================
# 2. STEP: TRANSFORM (Veri Dönüştürme ve Modelleme)
# ==========================================
def transform_data(df):
    print("[Transform] Veri temizleme ve DWH modeline uygun hesaplamalar yapılıyor...")
    
    # Brüt ve Net kazanç hesaplamaları yapılıyor (Metrik türetme)
    df['toplam_tutar'] = df['satis_adedi'] * df['birim_fiyat']
    df['net_kazanc'] = df['toplam_tutar'] - df['indirim_tutari']
    
    # Zaman boyutuna uygun surrogate key üretimi (YYYYMMDD formatında)
    df['tarih_key'] = df['siparis_tarihi'].str.replace('-', '').astype(int)
    
    # İş kurallarına göre müşteri ve ürün surrogate key simülasyonları
    df['musteri_key'] = df['musteri_id'] * 10  # DWH Surrogate Key mantığı
    df['urun_key'] = df['urun_id'] * 10
    
    return df

# ==========================================
# 3. STEP: LOAD (DWH'a Yükleme)
# ==========================================
def load_data(df):
    print("[Load] Dönüştürülen veriler Fact tablosuna (fact_satislar) yazılıyor...")
    
    # Test amaçlı yerel bir SQLite Veri Ambarı bağlantısı oluşturuluyor
    conn = sqlite3.connect('kurumsal_veri_ambari.db')
    
    # Veriyi DWH'taki 'fact_satislar' tablosuna ekle (Append modu)
    df.to_sql('fact_satislar', conn, if_exists='append', index=False)
    
    print("[Load] Veri yükleme başarıyla tamamlandı!")
    conn.close()

# ETL Pipeline Çalıştırma Akışı
if __name__ == "__main__":
    # 1. Veriyi Çek
    raw_df = extract_data()
    
    # 2. Veriyi Dönüştür
    transformed_df = transform_data(raw_df)
    
    # 3. Veriyi DWH'a Yükle
    load_data(transformed_df)
    
    print("=== ETL Süreci Başarıyla Sonuçlandı ===")
