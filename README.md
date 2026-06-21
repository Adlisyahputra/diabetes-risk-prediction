# 🩺 Diabetes Risk Prediction

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-009688?logo=xgboost&logoColor=white)
![Status](https://img.shields.io/badge/status-deployed-success)

> **TL;DR (English):** An end-to-end ML project predicting diabetes risk from clinical data. Compares 3 algorithms (Logistic Regression, Random Forest, XGBoost) combined with 2 imbalanced-data strategies (class weighting vs. SMOTE) across 6 pipeline configurations. The final model — Logistic Regression with balanced class weights — was deliberately chosen for its high Recall (87.9%) over models with higher accuracy, reflecting the priority of minimizing false negatives in a health-screening context. Deployed as an interactive Streamlit app with real-time probability scoring.
>
> 🔗 **Live demo:** *(akan ditambahkan setelah deployment)*

---

## 🧠 Tentang Project Ini

Project ini memprediksi **risiko diabetes** pada seseorang berdasarkan data klinis dan demografis, dengan fokus utama bukan hanya membangun model yang akurat, tetapi juga **memahami trade-off antar metrik evaluasi** dalam konteks medis — di mana kesalahan jenis tertentu (melewatkan kasus diabetes) jauh lebih krusial dibanding kesalahan jenis lain (false alarm).

Dataset yang digunakan berisi 100.000 data pasien dengan 8 fitur klinis (usia, gender, BMI, hipertensi, riwayat penyakit jantung, riwayat merokok, HbA1c level, dan blood glucose level), dengan target biner (diabetes / tidak diabetes).

## 🚀 Demo

*(Link akan ditambahkan setelah proses deployment ke Streamlit Community Cloud selesai)*

## ⚙️ Tech Stack

| Kategori | Tools |
|---|---|
| Bahasa | Python 3.12 |
| Data Processing | Pandas, NumPy |
| Machine Learning | scikit-learn, XGBoost, imbalanced-learn (SMOTE) |
| Visualisasi | Matplotlib, Seaborn |
| Model Persistence | Joblib |
| Web App / Deployment | Streamlit, Streamlit Community Cloud |

## 🔍 Proses & Metodologi

### 1. Exploratory Data Analysis (EDA)
- Identifikasi 3.854 baris duplikat (3.85%), dikonfirmasi sebagai *coincidental duplicate* (bukan error input) sebelum di-drop.
- Analisis outlier pada kolom kontinu menggunakan IQR. Ditemukan bahwa outlier pada `HbA1c_level` dan `blood_glucose_level` **100% berasal dari pasien positif diabetes** — sehingga dipertahankan sebagai sinyal prediktif penting, bukan dihapus sebagai noise.
- Distribusi target sangat imbalanced: **91.18% tidak diabetes vs 8.82% diabetes**.

### 2. Preprocessing
- `OneHotEncoder` dan `StandardScaler` diintegrasikan melalui `ColumnTransformer` dan `Pipeline` scikit-learn — bukan encoding manual — untuk memastikan konsistensi preprocessing antara data training dan data baru saat deployment.
- Dua jalur preprocessing disiapkan: dengan scaling (untuk Logistic Regression) dan tanpa scaling (untuk model berbasis tree).

### 3. Model Comparison
Enam kombinasi pipeline dilatih dan dievaluasi:

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| Logistic Regression (balanced) | 88.46% | 42.54% | **87.91%** | 57.34% | 96.01% |
| Random Forest (balanced) | 96.90% | 94.21% | 69.04% | 79.69% | 96.04% |
| XGBoost (balanced) | 91.47% | 50.96% | 87.44% | 64.39% | 97.43% |
| Logistic Regression (SMOTE) | 88.39% | 42.37% | 87.85% | 57.16% | 96.00% |
| Random Forest (SMOTE) | 96.74% | 90.10% | 70.81% | 79.30% | 95.99% |
| XGBoost (SMOTE) | 96.98% | 94.08% | 70.22% | **80.42%** | **97.51%** |

### 4. Pemilihan Model
Meski **XGBoost (SMOTE)** unggul di F1-Score dan ROC-AUC, **Logistic Regression (balanced)** dipilih sebagai model final karena Recall tertinggi (87.9%). Dalam konteks *screening* kesehatan, false negative (melewatkan kasus diabetes) memiliki konsekuensi jauh lebih serius dibanding false positive — sehingga Recall diprioritaskan di atas Accuracy maupun F1-Score.

### 5. Validasi
Learning curve dianalisis untuk memastikan model tidak overfitting/underfitting. Training score dan validation score berkonvergensi di ~0.88 tanpa gap signifikan, mengindikasikan generalisasi yang baik.

## 📁 Struktur Project

```
diabetes-risk-prediction/
├── app.py                              # Aplikasi Streamlit (entry point deployment)
├── diabetes_model.pkl                  # Pipeline (preprocessing + model) hasil training
├── requirements.txt                    # Dependencies untuk deployment
├── Diabetes.ipynb                      # Notebook lengkap: EDA, preprocessing, model comparison, evaluasi
├── diabetes_prediction_dataset.csv     # Dataset mentah
└── README.md
```

## 💻 Menjalankan Secara Lokal

```bash
git clone https://github.com/Adlisyahputra/diabetes-risk-prediction.git
cd diabetes-risk-prediction
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi akan terbuka otomatis di `http://localhost:8501`.

## 📌 Fitur Input

- **Age**, **Gender**, **BMI**
- **Hypertension**, **Heart Disease** (riwayat)
- **Smoking History**
- **HbA1c Level**, **Blood Glucose Level**

Output berupa prediksi biner (berisiko / tidak berisiko) beserta **probability score** dan insight bertingkat (rendah/sedang/tinggi).

## ⚠️ Disclaimer

Model ini dirancang sebagai **alat screening awal** dengan prioritas sensitivitas (Recall) tinggi, **bukan alat diagnosis medis**. Hasil prediksi tidak menggantikan pemeriksaan dan konsultasi dengan tenaga medis profesional.

## 🔮 Pengembangan Selanjutnya

- [ ] Feature importance visualization
- [ ] Eksperimen threshold tuning untuk optimasi precision-recall trade-off
- [ ] Integrasi dengan FastAPI untuk kebutuhan sistem lain

## 👤 Author

**Adli Syahputra**
GitHub: [@Adlisyahputra](https://github.com/Adlisyahputra)

---

⭐ Kalau project ini bermanfaat atau menginspirasi, jangan ragu untuk memberi star pada repo ini!
