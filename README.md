# Penyederhanaan Rasio Statistik Pemain FIFA (Algoritma Euclidean)

Aplikasi web berbasis **Python** dan **Streamlit** untuk menyederhanakan rasio statistik pemain pada dataset FIFA menggunakan **Algoritma Euclidean (FPB / GCD)** versi **Iteratif** dan **Rekursif**, sekaligus membandingkan waktu eksekusi (*running time*) keduanya pada berbagai ukuran input $n$.

* **Live Demo Aplikasi:** [gcd-fifa-f3kahbea8suzvwhpytm9gj.streamlit.app](https://gcd-fifa-f3kahbea8suzvwhpytm9gj.streamlit.app/)
* **Mata Kuliah:** Analisis Kompleksitas Algoritma
* **Kelas:** IF-50-EXT01
* **Dosen Pengampu:** OCH
* **Nomor Topik:** 74 — FPB / GCD (Algoritma Euclidean)

---

## Anggota Kelompok

| Nama | NIM |
| :--- | :--- |
| **Fahrul Redho** | `103012680008` |
| **Muhammad Daffa Ramadhan** | `103012680027` |

---

## Fitur Utama Aplikasi

1. **Penyederhanaan Rasio Atribut Pemain**
   Menghitung $\text{FPB}(a, b)$ dari dua atribut statistik numerik pemain (seperti `Finishing`, `ShotPower`, `Dribbling`, `SprintSpeed`, hingga `Special`) untuk menyederhanakan rasio $a : b$ menjadi bentuk paling sederhana $\frac{a}{\text{FPB}} : \frac{b}{\text{FPB}}$.
2. **Trace Langkah Algoritma Euclidean**
   Menampilkan tahapan pembagian modulo ($a = b \times q + r$) secara rinci untuk setiap pemain yang dipilih.
3. **Benchmark Running Time (Iteratif vs. Rekursif)**
   Mengukur waktu eksekusi menggunakan `time.perf_counter()` (dalam satuan milidetik) dari $n = 100$ hingga $n = 17.560$ baris data dan memvisualisasikannya dalam bentuk tabel serta grafik garis.

---

## Ringkasan Kompleksitas Algoritma

| Implementasi | Kompleksitas Waktu (*Time*) | Kompleksitas Ruang (*Space*) | Keterangan |
| :--- | :---: | :---: | :--- |
| **Euclidean Iteratif** | $O(\log(\min(a, b)))$ | $O(1)$ | Menggunakan perulangan `while` tanpa tambahan *call stack*. |
| **Euclidean Rekursif** | $O(\log(\min(a, b)))$ | $O(\log(\min(a, b)))$ | Menggunakan pemanggilan fungsi berulang hingga basis $b = 0$. |

---

## Struktur Repository

```text
gcd-fifa/
├── data/
│   └── FIFA17_official_data.csv   # Dataset statistik 17.560 pemain FIFA
├── app.py                         # Kode utama aplikasi Streamlit & algoritma GCD
├── requirements.txt               # Daftar dependensi Python (streamlit, pandas)
├── .gitignore
└── README.md