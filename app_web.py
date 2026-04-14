import streamlit as st
import requests
from datetime import datetime

# Konfigurasi halaman
st.set_page_config(page_title="Log Aktivitas", page_icon="📝")

# URL Apps Script Anda
URL_GAS = "https://script.google.com/macros/s/AKfycbxHrvaf-UlTAdPsR-l1FI43UTl9SB5MEJFQiWqMXWotEAdNtzcWRBAETDTeKPcjT-2Kww/exec"

st.title("📝 Catat Aktivitas Harian")
st.write("Isi formulir di bawah untuk simpan ke Google Sheets")

# Membuat Form di Web
with st.form("log_form", clear_on_submit=True):
    aktivitas = st.text_input("Apa yang dilakukan?")
    keterangan = st.text_area("Detail kegiatan")
    kategori = st.selectbox("Kategori", ["Belajar", "Kerja", "Istirahat", "Lainnya"])
    
    submit = st.form_submit_button("Simpan")

if submit:
    if aktivitas and keterangan:
        sekarang = datetime.now()
        data_log = {
            "tanggal": sekarang.strftime("%d/%m/%Y"),
            "waktu": sekarang.strftime("%H:%M:%S"),
            "aktivitas": aktivitas,
            "keterangan": keterangan,
            "kategori": kategori
        }
        
        try:
            respon = requests.post(URL_GAS, json=data_log)
            if respon.status_code == 200:
                st.success("✅ Data berhasil disimpan!")
            else:
                st.error("❌ Gagal menyimpan data.")
        except Exception as e:
            st.error(f"❌ Error koneksi: {e}")
    else:
        st.warning("⚠️ Mohon isi semua kolom!")