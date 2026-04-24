# 📱 Mobile Price Range Classification

Bu proje, mobil cihazların teknik donanım özelliklerinden yola çıkarak fiyat segmentlerini tahmin eden bir makine öğrenmesi sınıflandırma modelidir.

---

## 🎯 Problem Tanımı
Amaç, bir mobil cihazın teknik özelliklerine bakarak cihazın hangi fiyat segmentine ait olduğunu tahmin etmektir:
* **0** → Ucuz
* **1** → Orta
* **2** → Pahalı
* **3** → Çok Pahalı

Bu problem, **çok sınıflı sınıflandırma (multi-class classification)** olarak ele alınmıştır.

---

## 📊 Veri Seti
* **Toplam Gözlem:** 2000
* **Özellik Sayısı:** 20
* **Hedef Değişken:** `price_range`
* **Öne Çıkan Feature'lar:** RAM, Battery Power, Pixel Resolution, Internal Memory.

---

## ⚙️ Kullanılan Teknolojiler
* **Python**
* **Pandas / NumPy**
* **Scikit-learn**
* **Matplotlib / Seaborn**

---

## 🔍 Proje Pipeline
1. **Veri Yükleme:** `mobile_prices.csv`
2. **Keşifsel Veri Analizi (EDA):** Korelasyon (Heatmap) ve feature ilişkileri.
3. **Veri Ön İşleme:** `StandardScaler` ile ölçeklendirme, %80 Train / %20 Test ayrımı.
4. **Modelleme:** **Logistic Regression** (OvR - One vs Rest stratejisi).
5. **Değerlendirme:** Accuracy, Confusion Matrix ve Sınıflandırma raporu.

---

## 📈 Model Performansı

| Metric | Değer |
| :--- | :--- |
| **Accuracy** | %95.50 |
| **Macro F1** | 0.95 |
| **Weighted F1** | 0.95 |

### Sınıf Bazlı Performans
| Sınıf | Precision | Recall | F1-score |
| :--- | :--- | :--- | :--- |
| **Ucuz** | 0.98 | 0.98 | 0.98 |
| **Orta** | 0.94 | 0.92 | 0.93 |
| **Pahalı** | 0.94 | 0.92 | 0.93 |
| **Çok Pahalı** | 0.96 | 0.99 | 0.97 |

---

## 📉 Önemli Bulgular
* Model, Ucuz ve Çok Pahalı segmentlerde oldukça yüksek doğruluk sağlamaktadır.
* **Hatalar:** Genellikle "Orta" ve "Pahalı" segmentleri arasında oluşmaktadır. Bu durum, donanım özellikleri benzer cihazların pazarlama stratejileri nedeniyle farklı fiyatlandırıldığını göstermektedir.
* **En Etkili Değişkenler:** RAM, Battery Power, Pixel Resolution.

---

## 🚀 Projeyi Çalıştırma
```bash
# 1. Repo’yu klonla
git clone <repo-link>
cd mobile-price-classification

# 2. Gerekli kütüphaneleri yükle
pip install -r requirements.txt

# 3. Script’i çalıştır
python main.py
```


## 👤 Author
**Serdar ÖNAL**
*İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı*
