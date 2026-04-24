import streamlit as st
import joblib
import numpy as np
import pandas as pd

# 1. Sayfa Ayarları
st.set_page_config(page_title="Mobil Fiyat Tahminleyici", page_icon="📱")
st.title("📱 Mobil Cihaz Fiyat Segmenti Tahminleyici")
st.markdown("Cihazın teknik özelliklerini girin, modelimiz fiyat kategorisini belirlesin.")

# 2. Model ve Scaler Yükleme
@st.cache_resource
def load_assets():
    model = joblib.load('mobile_price_classifier.pkl')
    scaler = joblib.load('mobile_scaler.pkl')
    return model, scaler

model, scaler = load_assets()

# 3. Kullanıcı Girişleri
col1, col2 = st.columns(2)

with col1:
    ram = st.number_input("RAM (MB)", min_value=256, max_value=12000, value=2000)
    battery = st.number_input("Batarya Gücü (mAh)", min_value=500, max_value=20000, value=3000)
    px_width = st.number_input("Ekran Genişliği (px)", min_value=0, max_value=3000, value=1000)
    
with col2:
    internal_mem = st.number_input("Dahili Hafıza (GB)", min_value=2, max_value=512, value=32)
    n_cores = st.slider("İşlemci Çekirdek Sayısı", 1, 8, 4)
    touch_screen = st.selectbox("Dokunmatik Ekran", [0, 1], format_func=lambda x: "Evet" if x==1 else "Hayır")

# 4. Tahminleme Mantığı
if st.button("Fiyat Segmentini Tahmin Et"):
    # Girdi verisini modelin beklediği formata getir
    # NOT: Senin modelin 20 özellik bekliyorsa buraya eksik olanları 
    # varsayılan değerlerle (0 veya ortalama) eklemelisin.
    # Örnek olarak sadece bu değişkenleri kullanan bir feature listesi:
    input_features = np.array([[battery, 0, 1, 0, 0, 0, internal_mem, 0.5, 0, 0, 0, px_width, 1000, ram, 0, 0, n_cores, 0, 0, touch_screen]])
    
    # Ölçeklendirme
    scaled_data = scaler.transform(input_features)
    
    # Tahmin
    prediction = model.predict(scaled_data)
    segments = ["Ucuz", "Orta", "Pahalı", "Çok Pahalı"]
    
    st.success(f"Tahmini Fiyat Segmenti: {segments[prediction[0]]}")


# 5. İmza Bölümü
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center;'>
        <p><b>Serdar ÖNAL</b></p>
        <p style='font-size: 0.9em; color: #555;'>
            İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı
        </p>
        <p style='font-size: 0.8em; color: #888;'>
            © 2026 | Mobil Donanım Analiz Projesi
        </p>
    </div>
    """, 
    unsafe_allow_html=True
)