import streamlit as st
import pandas as pd

# Judul Aplikasi
st.title("Tebak Skor Piala Dunia 2026 - Babak 16 Besar")

# Inisialisasi Data Sederhana (Dalam praktek nyata, gunakan database)
if 'data_prediksi' not in st.session_state:
    st.session_state.data_prediksi = pd.DataFrame(columns=[
        'Nama', 'Pertandingan', 'Tebak Pemenang', 'Skor 1', 'Skor 2', 'Poin'
    ])

# Data Referensi Hasil Asli (Dikelola oleh Admin)
hasil_asli = {
    "CANADA vs MAROKO": {"Pemenang": "CANADA", "Skor 1": 2, "Skor 2": 1}
    # Tambahkan pertandingan lain di sini saat laga usai
}

st.header("Form Input Prediksi")
nama = st.selectbox("Nama Peserta", ["Peserta A", "Peserta B", "Peserta C"])
pertandingan = st.selectbox("Pertandingan", ["CANADA vs MAROKO", "LAINNYA vs LAINNYA"])

col1, col2, col3 = st.columns(3)
with col1:
    pemenang = st.text_input("Tim Pemenang (Lolos)")
with col2:
    skor1 = st.number_input("Skor Tim 1", min_value=0, step=1)
with col3:
    skor2 = st.number_input("Skor Tim 2", min_value=0, step=1)

if st.button("Kirim Prediksi"):
    # Cek Konsistensi (Error Checking)
    is_error = False
    if skor1 > skor2 and pemenang != "CANADA": # Asumsi Tim 1 adalah string pertama
        is_error = True
    elif skor2 > skor1 and pemenang != "MAROKO":
        is_error = True
        
    poin = 0
    if not is_error:
        # Cek Poin Jika Pertandingan Sudah Selesai (Ada di hasil_asli)
        if pertandingan in hasil_asli:
            asli = hasil_asli[pertandingan]
            if pemenang == asli["Pemenang"]:
                poin += 2
            if skor1 == asli["Skor 1"] and skor2 == asli["Skor 2"]:
                poin += 2
    else:
        st.error("Tebakan Error/Tidak Konsisten! Poin = 0")
        
    # Simpan ke dalam tabel
    baru = pd.DataFrame([{
        'Nama': nama, 'Pertandingan': pertandingan, 
        'Tebak Pemenang': pemenang, 'Skor 1': skor1, 'Skor 2': skor2, 'Poin': poin
    }])
    st.session_state.data_prediksi = pd.concat([st.session_state.data_prediksi, baru], ignore_index=True)
    st.success("Prediksi Berhasil Disimpan!")

st.markdown("---")
st.header("Klasemen Sementara")

if not st.session_state.data_prediksi.empty:
    # Akumulasi poin per peserta dan urutkan dari tertinggi
    klasemen = st.session_state.data_prediksi.groupby('Nama')['Poin'].sum().reset_index()
    klasemen = klasemen.sort_values(by='Poin', ascending=False).reset_index(drop=True)
    
    # Atur nomor peringkat mulai dari 1
    klasemen.index = klasemen.index + 1
    st.dataframe(klasemen)
else:
    st.info("Belum ada data prediksi yang masuk.")
