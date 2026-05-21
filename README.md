# Bike Sharing Demand Prediction

A Random Forest regression model that predicts hourly bike rental demand based on weather conditions, season, and datetime features, with a Streamlit web interface.

> **Note:** `model.pkl` is 71 MB — GitHub will warn about this file but it is within the 100 MB limit.

---

## English

### About

This project builds a regression model to forecast how many bikes will be rented each hour in a bike-sharing system. Features include weather conditions (temperature, humidity, wind speed), seasonal information, and time-of-day patterns. The trained model is served via a Streamlit web application for real-time predictions.

### Features

- Hourly bike rental demand forecasting
- Feature engineering: weather, season, hour-of-day, weekday/weekend
- Random Forest regression model
- Streamlit web app for interactive demand prediction

### Dataset

**Files:** `train.csv` (0.62 MB), `test.csv` (0.31 MB)

| Feature | Description |
|---|---|
| datetime | Hourly timestamp |
| season | 1=Spring, 2=Summer, 3=Fall, 4=Winter |
| holiday | Is this day a holiday? |
| workingday | Is this a working day? |
| weather | 1=Clear, 2=Mist, 3=Light Snow, 4=Heavy Rain |
| temp | Temperature in Celsius |
| atemp | "Feels like" temperature |
| humidity | Relative humidity |
| windspeed | Wind speed |
| **count (target)** | Total rental count per hour |

**Source:** [Kaggle — Bike Sharing Demand](https://www.kaggle.com/c/bike-sharing-demand)

### Model Architecture / Tech Stack

- **Model:** Random Forest Regressor (scikit-learn)
- **Serialization:** joblib → `model.pkl` (71 MB)
- **Tech Stack:** Python · scikit-learn · pandas · NumPy · Seaborn · Matplotlib · joblib · Streamlit

### Results / Performance

The Random Forest model captures seasonal and weather-based patterns effectively. Evaluation metrics (RMSE, R²) are detailed in the notebook.

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Requirements

```
pandas
numpy
scikit-learn
seaborn
matplotlib
joblib
streamlit
```

---

## Türkçe

### Hakkında

Bu proje, bisiklet paylaşım sisteminde her saat kaç bisiklet kiralanacağını tahmin eden bir regresyon modeli oluşturur. Özellikler; hava koşullarını (sıcaklık, nem, rüzgar hızı), mevsim bilgilerini ve günün saatine göre kalıpları içerir. Eğitilmiş model, gerçek zamanlı tahminler için Streamlit web uygulaması üzerinden sunulur.

### Özellikler

- Saatlik bisiklet kiralama talebi tahmini
- Özellik mühendisliği: hava, mevsim, günün saati, hafta içi/sonu
- Random Forest regresyon modeli
- Etkileşimli talep tahmini için Streamlit web uygulaması

### Veri Seti

**Dosyalar:** `train.csv` (0,62 MB), `test.csv` (0,31 MB)

| Özellik | Açıklama |
|---|---|
| datetime | Saatlik zaman damgası |
| season | 1=İlkbahar, 2=Yaz, 3=Sonbahar, 4=Kış |
| holiday | Bu gün tatil mi? |
| workingday | Bu gün çalışma günü mü? |
| weather | 1=Açık, 2=Sisli, 3=Hafif Kar, 4=Şiddetli Yağmur |
| temp | Celsius cinsinden sıcaklık |
| atemp | "Hissedilen" sıcaklık |
| humidity | Bağıl nem |
| windspeed | Rüzgar hızı |
| **count (hedef)** | Saatteki toplam kiralama sayısı |

**Kaynak:** [Kaggle — Bisiklet Paylaşım Talebi](https://www.kaggle.com/c/bike-sharing-demand)

### Model Mimarisi / Teknoloji Yığını

- **Model:** Random Forest Regressor (scikit-learn)
- **Serileştirme:** joblib → `model.pkl` (71 MB)
- **Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · Seaborn · Matplotlib · joblib · Streamlit

### Sonuçlar / Performans

Random Forest modeli mevsimsel ve hava tabanlı kalıpları etkin biçimde yakalar. Değerlendirme metrikleri (RMSE, R²) notebook'ta ayrıntılı olarak sunulmaktadır.

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Gereksinimler

```
pandas
numpy
scikit-learn
seaborn
matplotlib
joblib
streamlit
```
