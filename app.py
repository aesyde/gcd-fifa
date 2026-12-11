import os
import time
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Tubes AKA - FPB Euclidean (FIFA Stats)",
    layout="wide"
)

# ==========================================
# 1. IMPLEMENTASI ALGORITMA EUCLIDEAN
# Kompleksitas Waktu: O(log(min(a, b)))
# ==========================================
def gcd_iterative(a: int, b: int) -> int:
    a, b = abs(int(a)), abs(int(b))
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    a, b = abs(int(a)), abs(int(b))
    if b == 0:
        return a
    return gcd_recursive(b, a % b)


def gcd_steps(a: int, b: int) -> list[dict]:
    """Mencatat langkah-langkah modulo algoritma Euclidean."""
    a, b = abs(int(a)), abs(int(b))
    steps = []
    step_num = 1
    while b != 0:
        q = a // b
        r = a % b
        steps.append({
            "Langkah": step_num,
            "Persamaan": f"{a} = {b} × {q} + {r}",
            "a": a,
            "b": b,
            "Sisa (a mod b)": r
        })
        a, b = b, r
        step_num += 1
    return steps


# ==========================================
# 2. LOAD DATASET FIFA
# ==========================================
@st.cache_data
def load_data(file_source) -> pd.DataFrame:
    df = pd.read_csv(file_source)
    if "Name" in df.columns:
        df["Name"] = df["Name"].astype(str).str.strip()
    if "Club" in df.columns:
        df["Club"] = df["Club"].fillna("Free Agent").astype(str).str.strip()
    return df


st.title("Penyederhanaan Rasio Statistik Pemain FIFA (Algoritma Euclidean)")
st.caption("Tugas Besar Analisis Kompleksitas Algoritma | Kelas IF-50-EXT01 | Kompleksitas: O(log(min(a, b)))")

default_path = os.path.join("data", "FIFA17_official_data.csv")
df = None

if os.path.exists(default_path):
    df = load_data(default_path)
else:
    st.warning("File `data/FIFA17_official_data.csv` belum ditemukan. Upload file CSV secara manual di bawah ini:")
    uploaded = st.file_uploader("Upload FIFA17_official_data.csv", type=["csv"])
    if uploaded is not None:
        df = load_data(uploaded)

if df is not None:
    numeric_cols = [
        "Finishing", "ShotPower", "Dribbling", "BallControl",
        "ShortPassing", "LongPassing", "Crossing", "SprintSpeed",
        "Acceleration", "Stamina", "Strength", "Overall", "Potential", "Special"
    ]
    available_cols = [c for c in numeric_cols if c in df.columns]

    # ==========================================
    # BAGIAN A: PENYEDERHANAAN RASIO & TRACE
    # ==========================================
    st.subheader("1. Penyederhanaan Rasio Statistik Pemain")
    col1, col2, col3 = st.columns(3)
    with col1:
        col_a = st.selectbox("Pilih Atribut Statistik A", available_cols, index=0)
    with col2:
        default_b = 1 if len(available_cols) > 1 else 0
        col_b = st.selectbox("Pilih Atribut Statistik B", available_cols, index=default_b)
    with col3:
        jumlah_tampil = st.slider("Jumlah Baris Tabel", min_value=5, max_value=50, value=15)

    # Validasi jika atribut A dan B sama
    if col_a == col_b:
        st.warning("Atribut Statistik A dan Atribut Statistik B tidak boleh sama. Silakan pilih dua atribut yang berbeda.")
        st.stop()

    clean_df = df[["Name", "Club", col_a, col_b]].dropna().copy()
    clean_df[col_a] = clean_df[col_a].astype(int)
    clean_df[col_b] = clean_df[col_b].astype(int)

    sample_df = clean_df.head(jumlah_tampil).copy()
    fpb_list = []
    rasio_awal = []
    rasio_sederhana = []

    for a, b in zip(sample_df[col_a], sample_df[col_b]):
        g = gcd_iterative(a, b)
        fpb_list.append(g)
        rasio_awal.append(f"{a} : {b}")
        if g > 0:
            rasio_sederhana.append(f"{a // g} : {b // g}")
        else:
            rasio_sederhana.append("0 : 0")

    sample_df["Rasio Awal"] = rasio_awal
    sample_df["FPB (GCD)"] = fpb_list
    sample_df["Rasio Sederhana"] = rasio_sederhana

    st.dataframe(sample_df, use_container_width=True, hide_index=True)

    # Trace langkah per langkah untuk 1 pemain
    with st.expander("Lihat Detail Langkah Algoritma Euclidean (1 Pemain)"):
        pilih_pemain = st.selectbox("Pilih Pemain", sample_df["Name"].tolist())
        row_pemain = sample_df[sample_df["Name"] == pilih_pemain].iloc[0]
        val_a, val_b = int(row_pemain[col_a]), int(row_pemain[col_b])
        hasil_fpb = int(row_pemain["FPB (GCD)"])

        st.write(
            f"**{pilih_pemain}** ({row_pemain['Club']}) — "
            f"`{col_a} = {val_a}`, `{col_b} = {val_b}` $\\rightarrow$ "
            f"**FPB = {hasil_fpb}**, Rasio Sederhana = **{row_pemain['Rasio Sederhana']}**"
        )
        steps = gcd_steps(val_a, val_b)
        if steps:
            st.table(pd.DataFrame(steps))

    # ==========================================
    # BAGIAN B: BENCHMARK RUNNING TIME
    # ==========================================
    st.divider()
    st.subheader("2. Analisis Kompleksitas: Euclidean Iteratif vs Rekursif")
    st.write(
        "Pengukuran waktu eksekusi total (dalam milidetik) untuk memproses $n$ pasangan data "
        f"(`{col_a}` dan `{col_b}`) dari dataset FIFA."
    )

    total_rows = len(clean_df)
    kandidat_n = [100, 500, 1000, 2500, 5000, 10000, 15000, total_rows]
    sizes = sorted(list(set(n for n in kandidat_n if n <= total_rows)))

    if st.button("Jalankan Benchmark Running Time", type="primary"):
        hasil_bench = []
        for n in sizes:
            sub = clean_df.iloc[:n]
            pairs = list(zip(sub[col_a], sub[col_b]))

            # Ukur Iteratif
            t0 = time.perf_counter()
            for a, b in pairs:
                gcd_iterative(a, b)
            t_iter_ms = (time.perf_counter() - t0) * 1000

            # Ukur Rekursif
            t0 = time.perf_counter()
            for a, b in pairs:
                gcd_recursive(a, b)
            t_rec_ms = (time.perf_counter() - t0) * 1000

            hasil_bench.append({
                "Jumlah Data (n)": n,
                "Iteratif (ms)": round(t_iter_ms, 4),
                "Rekursif (ms)": round(t_rec_ms, 4),
            })

        bench_df = pd.DataFrame(hasil_bench)

        c_table, c_chart = st.columns([1, 1.4])
        with c_table:
            st.markdown("**Tabel Waktu Eksekusi**")
            st.dataframe(bench_df, use_container_width=True, hide_index=True)
        with c_chart:
            st.markdown("**Grafik Perbandingan Running Time**")
            chart_df = bench_df.set_index("Jumlah Data (n)")[["Iteratif (ms)", "Rekursif (ms)"]]
            st.line_chart(chart_df)