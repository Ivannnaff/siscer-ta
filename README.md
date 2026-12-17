# SISCER — Sistem Pakar Diagnosis Kerusakan Laptop

Aplikasi web **sistem pakar** untuk mendiagnosis kerusakan laptop berdasarkan gejala yang dialami pengguna. Sistem menalar gejala menggunakan metode **Forward Chaining** dan menampilkan kemungkinan kerusakan, tingkat keyakinan, urgensi, penyebab, langkah penanganan, serta rekomendasi servis.

Dibangun dengan **Python** dan **Streamlit**, basis pengetahuan berisi **12 jenis kerusakan** dan **49 gejala** yang dikelompokkan ke dalam 10 kategori.

---

## Fitur

- **Diagnosis forward chaining** dari gejala yang dipilih pengguna
- **10 kategori gejala** dalam kartu yang bisa dibuka-tutup (state tiap kategori tetap tersimpan saat memilih)
- **Minimal 2 gejala** untuk menjalankan diagnosis
- **Peringkat kemungkinan kerusakan** diurutkan dari tingkat keyakinan tertinggi
- **Skor keyakinan (confidence)** dan **tingkat urgensi** tiap kerusakan
- **Detail hasil** dalam tab: Deskripsi & Penyebab, Langkah Penanganan, Rekomendasi Servis, Gejala yang Cocok
- **Tombol Reset** untuk membersihkan semua pilihan gejala
- **UI modern clean** dengan palet indigo, kartu rounded, dan sidebar gradasi

---

## Metode Inferensi

Forward Chaining mencocokkan gejala pengguna dengan aturan tiap kerusakan:

1. **Semua gejala `required`** harus dipilih.
2. **Minimal 1 gejala `pendukung`** harus dipilih.
3. Jika aturan terpenuhi, kerusakan masuk ke hasil dengan skor:

```
confidence = (jumlah gejala cocok / total gejala aturan) × 100%
```

Hasil diurutkan dari `confidence` tertinggi.

> Jika tidak ada aturan yang terpenuhi, sistem menampilkan pesan **"Tidak ada kerusakan yang teridentifikasi"**. Ini perilaku yang benar — sistem tidak memaksakan kesimpulan tanpa bukti yang cukup.

---

## Basis Pengetahuan

| Kode | Kerusakan | Gejala Required | Gejala Pendukung | Urgensi |
|---|---|---|---|---|
| K01 | Baterai Rusak | G03, G04 | G05, G02 | Sedang |
| K02 | Charger / Adaptor Rusak | G06 | G07, G08, G03 | Tinggi |
| K03 | Overheat (Panas Berlebih) | G15 | G02, G12, G16, G09 | Tinggi |
| K04 | RAM Bermasalah | G11 | G10, G31, G32, G33 | Tinggi |
| K05 | Storage / HDD / SSD Rusak | G18 | G17, G19, G20, G13 | Sangat Tinggi |
| K06 | Layar Rusak | G21 | G22, G23, G24, G25, G26 | Tinggi |
| K07 | GPU / Kartu Grafis Bermasalah | G27 | G28, G29, G30, G25 | Tinggi |
| K08 | Keyboard Rusak | G34 | G35, G36, G37 | Sedang |
| K09 | Touchpad Rusak | G38 | G39, G40, G41 | Rendah |
| K10 | WiFi / Kartu Jaringan Bermasalah | G42 | G43, G44, G45 | Sedang |
| K11 | Speaker / Audio Bermasalah | G46 | G47, G48, G49 | Rendah |
| K12 | Motherboard Bermasalah | G01 | G33, G11, G12, G20 | Sangat Tinggi |

Daftar lengkap deskripsi gejala ada di [`data/knowledge_base.py`](data/knowledge_base.py).

---

## Struktur Proyek

```
siscer/
├── app.py                       # Antarmuka Streamlit + UI
├── engine/
│   ├── __init__.py
│   └── forward_chaining.py      # Mesin inferensi forward chaining
├── data/
│   ├── __init__.py
│   └── knowledge_base.py        # Basis pengetahuan (gejala & kerusakan)
├── requirements.txt
└── README.md
```

---

## Menjalankan Aplikasi

**Prasyarat:** Python 3.9+ dan pip.

> Sudah pernah clone/install sebelumnya? Jalankan `git pull`, lalu `pip install --upgrade -r requirements.txt` agar Streamlit ter-update (minimal 1.50).

```bash
# 1. (Opsional) buat virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 2. Install dependency
pip install -r requirements.txt

# 3. Jalankan aplikasi
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`.

---

## Cara Penggunaan

1. Buka salah satu kategori gejala lalu centang gejala yang dialami laptop.
2. Pilih minimal **2 gejala** (boleh dari kategori yang sama atau berbeda).
3. Klik **Jalankan Diagnosis**.
4. Lihat daftar kemungkinan kerusakan, tingkat keyakinan, dan detail tiap hasil.
5. Gunakan **Reset** untuk menghapus semua pilihan.

### Contoh

Centang gejala pada kategori **Daya & Baterai**:

- Baterai tidak terisi meski sudah dicolok charger (`G03`)
- Baterai cepat habis / tidak tahan lama (`G04`)
- Indikator baterai tidak muncul / tidak terdeteksi (`G05`)

Hasil: **Baterai Rusak — 75% — urgensi Sedang**.

Pilihan lintas kategori juga didukung, misalnya menambahkan `G17`, `G18` (Storage) dan `G21`, `G22` (Layar) akan memunculkan **Storage / HDD / SSD Rusak** dan **Layar Rusak** sekaligus.

---

## Disclaimer

Hasil diagnosis bersifat **referensi** berdasarkan basis pengetahuan yang telah disusun dan tidak menggantikan pemeriksaan langsung oleh teknisi profesional.
