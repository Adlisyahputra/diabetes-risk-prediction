import streamlit as st
import pandas as pd
import joblib

# ============================================
# LOAD MODEL (Pipeline lengkap: preprocessing + model)
# ============================================
model = joblib.load("diabetes_model.pkl")

# ============================================
# KONFIGURASI HALAMAN
# ============================================
st.set_page_config(page_title="Diabetes Risk Screening", page_icon="🩺")

st.title("🩺 Diabetes Risk Screening")
st.write("Masukkan data berikut untuk memprediksi risiko diabetes. Hasil ini bersifat screening awal, bukan diagnosis medis — tetap konsultasikan dengan dokter untuk kepastian.")

st.divider()

# ============================================
# FORM INPUT
# ============================================
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Usia (Age)", min_value=0, max_value=120, value=35)
    bmi = st.number_input("BMI (Body Mass Index)", min_value=10.0, max_value=95.0, value=25.0, step=0.1)
    hba1c_level = st.number_input("HbA1c Level (%)", min_value=3.0, max_value=9.5, value=5.5, step=0.1)
    blood_glucose_level = st.number_input("Blood Glucose Level (mg/dL)", min_value=50, max_value=400, value=120)

with col2:
    gender = st.selectbox("Gender", ["Male", "Female"])
    hypertension = st.selectbox("Punya Hipertensi?", ["Ya", "Tidak"])
    heart_disease = st.selectbox("Punya Riwayat Penyakit Jantung?", ["Ya", "Tidak"])
    smoking_history = st.selectbox(
        "Riwayat Merokok",
        ["never", "No Info", "former", "current", "not current", "ever"]
    )

st.divider()

# ============================================
# PREDIKSI
# ============================================
if st.button("🔍 Cek Risiko Diabetes", type="primary"):

    # Buat DataFrame dari input (data mentah, TANPA encoding manual)
    # Karena Pipeline sudah include preprocessing, cukup kirim data mentah
    input_data = pd.DataFrame([{
        "gender": gender,
        "age": age,
        "hypertension": 1 if hypertension == "Ya" else 0,
        "heart_disease": 1 if heart_disease == "Ya" else 0,
        "smoking_history": smoking_history,
        "bmi": bmi,
        "HbA1c_level": hba1c_level,
        "blood_glucose_level": blood_glucose_level
    }])

    # Prediksi langsung — encoding & scaling otomatis terjadi di dalam Pipeline
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]  # probabilitas kelas "diabetes"

    # Tampilkan hasil
    st.divider()

    if prediction == 1:
        st.error(f"⚠️ **Berisiko Diabetes** (probabilitas: {probability:.1%})")
    else:
        st.success(f"✅ **Risiko Rendah** (probabilitas diabetes: {probability:.1%})")

    # Progress bar visual untuk probability
    st.write("**Tingkat Risiko:**")
    st.progress(float(probability))

    # Insight tambahan berdasarkan level risiko
    if probability >= 0.7:
        st.warning("Probabilitas tergolong tinggi. Sangat disarankan untuk melakukan pemeriksaan medis lebih lanjut.")
    elif probability >= 0.4:
        st.info("Probabilitas tergolong sedang. Pertimbangkan untuk memeriksakan diri secara berkala.")
    else:
        st.info("Probabilitas tergolong rendah. Tetap jaga gaya hidup sehat.")

    st.caption("Catatan: Model ini dirancang sebagai alat screening awal dengan prioritas recall tinggi (cenderung sensitif), bukan alat diagnosis. Hasil positif tidak selalu berarti diabetes — selalu konfirmasi dengan tenaga medis profesional.")
