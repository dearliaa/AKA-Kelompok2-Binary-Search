import time
import pandas as pd
import streamlit as st
from algoritma import *

st.set_page_config(page_title="Pencarian Lagu Berdasarkan Tempo", page_icon="🎵", layout="wide")

st.markdown("""
<style>
.header {background: linear-gradient(90deg, #1DB954, #191414); padding: 28px;
         border-radius: 16px; margin-bottom: 20px;}
.header h1 {margin: 0; color: white;}
.header p {margin: 6px 0 0 0; color: white; opacity: .85;}
[data-testid="stMetric"] {background: rgba(29,185,84,0.12); border: 1px solid #1DB954;
         padding: 14px; border-radius: 12px;}
</style>
<div class="header">
  <h1>🎵 Pencarian Lagu Berdasarkan Rentang Tempo</h1>
  <p>Perbandingan Binary Search iteratif vs rekursif (lower bound &amp; upper bound)</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data
def ambil():
    return muat_data()

df = ambil()
t = df["tempo"].tolist()

def ukur(f_low, f_up, a, b, ulang=2000):
    s = time.perf_counter()
    for _ in range(ulang):
        i = f_low(t, a)
        j = f_up(t, b)
    return i, j, (time.perf_counter() - s) / ulang * 1e6

# ---------- Sidebar ----------
st.sidebar.header("⚙️ Pengaturan")
a, b = st.sidebar.slider("Rentang tempo (BPM)", float(t[0]), float(t[-1]), (100.0, 120.0), step=0.5)
mode = st.sidebar.radio("Algoritma untuk hasil", ["Iteratif", "Rekursif"])
tampil = st.sidebar.number_input("Jumlah baris ditampilkan", 5, 500, 20)
st.sidebar.caption(f"Total data: {len(t):,} lagu (sudah terurut berdasarkan tempo)")

tab1, tab2, tab3 = st.tabs(["🔍 Pencarian", "📈 Running Time", "📘 Tentang Algoritma"])

# ---------- Tab 1 ----------
with tab1:
    i1, j1, w_iter = ukur(lower_iter, upper_iter, a, b)
    i2, j2, w_rec = ukur(lower_rec, upper_rec, a, b)
    i, j = (i1, j1) if mode == "Iteratif" else (i2, j2)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Lagu ditemukan", f"{j - i:,}")
    c2.metric("Indeks awal - akhir", f"{i} - {j}")
    c3.metric("Waktu iteratif", f"{w_iter:.2f} µs")
    c4.metric("Waktu rekursif", f"{w_rec:.2f} µs")

    if j <= i:
        st.warning("Tidak ada lagu di rentang tempo ini.")
    else:
        hasil = df.iloc[i:j]
        kolom = [c for c in ["track_name", "artists", "album_name", "tempo"] if c in hasil.columns]

        kiri, kanan = st.columns([3, 2])
        with kiri:
            st.subheader("Daftar lagu")
            st.dataframe(hasil[kolom].head(int(tampil)), use_container_width=True)
        with kanan:
            st.subheader("Sebaran tempo hasil")
            sebaran = pd.cut(hasil["tempo"], bins=10).value_counts().sort_index()
            sebaran.index = sebaran.index.astype(str)
            st.bar_chart(sebaran, color="#1DB954")

# ---------- Tab 2 ----------
with tab2:
    st.subheader("Hasil uji running time")
    uji = pd.DataFrame({
        "n": [1, 10, 100, 1000, 10000, 50000, 113843],
        "Iteratif (µs)": [0.548, 1.311, 2.051, 3.277, 5.644, 6.116, 6.558],
        "Rekursif (µs)": [1.202, 1.368, 3.082, 4.087, 6.862, 7.373, 8.144],
    }).set_index("n")
    kiri, kanan = st.columns([2, 3])
    with kiri:
        st.dataframe(uji, use_container_width=True)
    with kanan:
        st.line_chart(uji, color=["#1DB954", "#FF7F0E"])
    st.caption("Sumbu x berupa urutan ukuran input. Waktu naik pelan walau n naik drastis, sesuai O(log n).")

# ---------- Tab 3 ----------
with tab3:
    st.subheader("Perbandingan teori")
    teori = pd.DataFrame({
        "Versi": ["Iteratif", "Rekursif"],
        "Kompleksitas waktu": ["O(log n)", "O(log n)"],
        "Kompleksitas ruang": ["O(1)", "O(log n)"],
        "Catatan": ["Pakai perulangan while", "Pakai pemanggilan fungsi berulang (call stack)"],
    })
    st.table(teori)
    st.info("Cara kerja: lower bound mencari posisi pertama dengan tempo ≥ batas bawah, "
            "upper bound mencari posisi pertama dengan tempo > batas atas. "
            "Lagu di antara dua posisi itu adalah hasilnya.")