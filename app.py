import streamlit as st
import pandas as pd

# ==========================================
# 1. DAFTAR NAMA PESERTA PERMANEN
# Silakan edit/tambah nama-nama di bawah ini sesuai anggota grup WA Anda
# ==========================================
DAFTAR_PESERTA = [
    "Adi",
    "Abdurrafiq",
    "Afghan",
    "Alfrino",
    "Andre",
    "Andri",
    "Angi",
    "Anti",
    "Arzil",
    "Azis",
    "Bayu",
    "Edy",
    "Bambang",
    "Bobby",
    "Dayan",
    "Everly",
    "Fatrina",
    "Hartono",
    "Hasto",
    "Ita",
    "Liza",
    "Lukito",
    "Lukman",
    "Maftukhah",
    "Mikael",
    "Rio",
    "Rizki",
    "Rudolf",
    "Sanny",
    "TanTaiUI",
    "Untung",
    "Upik",
    "Victor",
    "Widarto",
    "Wijaya",
    "Wisnu",
    "Zulfikar"
]

# ==========================================
# 2. JADWAL RESMI 16 BESAR PIALA DUNIA 2026
# ==========================================
JADWAL_PERTANDINGAN = [
    "Kanada vs Maroko",
    "Paraguay vs Prancis",
    "Brasil vs Norwegia",
    "Meksiko vs Inggris",
    "Portugal vs Spanyol",
    "Amerika Serikat vs Belgia",
    "Argentina vs Mesir",
    "Swiss vs Kolombia"
]

# ==========================================
# 3. KUNCI JAWABAN (Diisi oleh Admin)
# Isi hasil di sini SETELAH pertandingan usai
# ==========================================
hasil_asli = {
    # Contoh cara mengisi (hapus tanda pagar '#' di awal baris untuk mengaktifkan):
    # "Kanada vs Maroko": {"Pemenang": "Kanada", "Skor 1": 2, "Skor 2": 1},
    # "Paraguay vs Prancis": {"Pemenang": "Prancis", "Skor 1": 0, "Skor 2": 2},
}

# --- KONFIGURASI TAMPILAN ---
st.set_page_config(page_title="Tebak Skor 16 Besar", layout="centered")
st.title("🏆 Tebak Skor 16 Besar")
st.markdown("**Piala Dunia 2026**")

# Inisialisasi Penyimpanan Data Sementara
if 'data_prediksi' not in st.session_state:
    st.session_state.data_prediksi = pd.DataFrame(columns=[
        'Nama', 'Pertandingan', 'Tebak Pemenang', 'Skor 1', 'Skor 2', 'Poin'
    ])

st.markdown("---")
st.header("📋 Form Input Prediksi")

# Input Nama
nama = st.selectbox("Nama Peserta", DAFTAR_PESERTA)

# Input Pertandingan
pertandingan = st.selectbox("Pertandingan", JADWAL_PERTANDINGAN)
tim1, tim2 = pertandingan.split(" vs ")

st.markdown("##### Masukkan Prediksi Anda")
col1, col2, col3 = st.columns(3)

with col1:
    # Dropdown pemenang otomatis menyesuaikan tim yang bertanding
    pemenang = st.selectbox("Tim Pemenang (Lolos)", [tim1, tim2])
with col2:
    skor1 = st.number_input(f"Skor {tim1}", min_value=0, step=1, key="skor1")
with col3:
    skor2 = st.number_input(f"Skor {tim2}", min_value=0, step=1, key="skor2")

# TIPS UNTUK ADMIN:
# Untuk menutup form sebelum pertandingan dimulai, tambahkan tanda '#' di depan tulisan 'if st.button'
if st.button("Kirim Prediksi"):
    
    # Mencegah input ganda dari peserta yang sama untuk pertandingan yang sama
    sudah_ada = st.session_state.data_prediksi[
        (st.session_state.data_prediksi['Nama'] == nama) & 
        (st.session_state.data_prediksi['Pertandingan'] == pertandingan)
    ]
    
    if not sudah_ada.empty:
        st.warning(f"Ups! {nama} sudah mengirim prediksi untuk laga {pertandingan}. Tidak bisa kirim 2 kali!")
    else:
        # Cek Konsistensi Logika Input
        is_inconsistent = False
        if skor1 > skor2 and pemenang == tim2:
            is_inconsistent = True
        elif skor2 > skor1 and pemenang == tim1:
            is_inconsistent = True
            
        poin = 0
        if is_inconsistent:
            st.error("❌ Tebakan Error! Tim Pemenang tidak sesuai dengan skor (Tidak Konsisten). Poin = 0")
        else:
            # Hitung poin berdasarkan aturan jika hasil asli sudah dimasukkan admin
            if pertandingan in hasil_asli:
                asli = hasil_asli[pertandingan]
                benar_pemenang = (pemenang == asli["Pemenang"])
                benar_skor = (skor1 == asli["Skor 1"] and skor2 == asli["Skor 2"])
                
                if benar_pemenang:
                    poin += 2
                    
                if benar_skor:
                    # Aturan Ketat: Salah tebak pemenang tapi benar skor = 0 poin (dianggap tidak matching/error)
                    if not benar_pemenang:
                        poin = 0
                    else:
                        poin += 2
            
            st.success(f"✅ Mantap! Prediksi dari {nama} berhasil disimpan.")
            
        # Menyimpan data ke dalam tabel klasemen
        baru = pd.DataFrame([{
            'Nama': nama, 'Pertandingan': pertandingan, 
            'Tebak Pemenang': pemenang, 'Skor 1': skor1, 'Skor 2': skor2, 'Poin': poin
        }])
        st.session_state.data_prediksi = pd.concat([st.session_state.data_prediksi, baru], ignore_index=True)

st.markdown("---")
st.header("🏆 Klasemen Sementara")

if not st.session_state.data_prediksi.empty:
    # Mengakumulasi total poin per peserta
    klasemen = st.session_state.data_prediksi.groupby('Nama')['Poin'].sum().reset_index()
    # Mengurutkan dari poin tertinggi ke terendah
    klasemen = klasemen.sort_values(by='Poin', ascending=False).reset_index(drop=True)
    # Merapikan nomor urut agar dimulai dari 1
    klasemen.index = klasemen.index + 1
    
    st.dataframe(klasemen, use_container_width=True)
    
    with st.expander("Lihat Riwayat Lengkap Tebakan"):
        st.dataframe(st.session_state.data_prediksi, use_container_width=True)
else:
    st.info("Belum ada data prediksi yang masuk. Jadilah yang pertama!")
