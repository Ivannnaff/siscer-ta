# Materi Presentasi SISCER

**SISCER — Sistem Pakar Diagnosis Kerusakan Laptop**
Metode: Forward Chaining · Python + Streamlit

---

## 1. Ringkasan Singkat (untuk pembuka)

SISCER adalah aplikasi web sistem pakar yang membantu pengguna mendeteksi kemungkinan kerusakan laptop dari gejala yang dialami. Sistem mencocokkan gejala dengan aturan pakar, lalu menampilkan daftar kerusakan beserta tingkat keyakinan, urgensi, penyebab, langkah penanganan, estimasi biaya, dan rekomendasi servis.

**Angka kunci:**
- 49 gejala (`G01`–`G49`)
- 12 jenis kerusakan (`K01`–`K12`)
- 10 kategori gejala
- Metode: Forward Chaining
- Teknologi: Python, Streamlit, HTML/CSS kustom

---

## 2. Latar Belakang & Tujuan

**Masalah:**
- Pengguna awam sering tidak tahu gejala yang dialami mengarah ke kerusakan apa.
- Diagnosis awal membutuhkan waktu dan pengetahuan teknis.
- Pengguna perlu panduan awal sebelum membawa laptop ke teknisi.

**Tujuan SISCER:**
1. Menerjemahkan gejala menjadi kemungkinan kerusakan secara sistematis.
2. Menjelaskan alasan dan tingkat keyakinan hasil diagnosis.
3. Memberikan langkah penanganan awal dan rekomendasi servis.
4. Menyajikan hasil dengan antarmuka yang mudah digunakan.

**Batasan:** hasil bersifat referensi, bukan pengganti pemeriksaan teknisi.

---

## 3. Konsep Forward Chaining

Forward Chaining adalah penalaran **data-driven**: dimulai dari fakta (gejala yang dipilih pengguna), lalu mencocokkan aturan untuk menghasilkan kesimpulan (kerusakan).

Alur:

```text
Gejala pengguna
      ↓
Cocokkan dengan aturan setiap kerusakan
      ↓
Semua gejala required terpenuhi?
Minimal 1 gejala pendukung terpenuhi?
      ↓
Hitung confidence
      ↓
Urutkan dari confidence tertinggi
      ↓
Tampilkan hasil + rekomendasi
```

**Aturan pencocokan per kerusakan:**
- Semua `gejala_required` **wajib** dipilih (logika AND).
- Minimal **1** `gejala_pendukung` harus dipilih (logika OR).
- Jika syarat tidak terpenuhi, kerusakan tidak masuk hasil.

**Rumus confidence:**

```text
confidence = (jumlah gejala cocok / total gejala aturan) × 100%
```

---

## 4. Basis Pengetahuan

Basis pengetahuan berada di `data/knowledge_base.py` dan terdiri dari dua dictionary:
- `GEJALA`: kode gejala → deskripsi gejala.
- `KERUSAKAN`: kode kerusakan → nama, aturan gejala, deskripsi, penyebab, solusi, rekomendasi servis, estimasi biaya, tingkat urgensi.

### Tabel aturan (12 kerusakan)

| Kode | Kerusakan | Required | Pendukung | Urgensi |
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

### 10 kategori gejala di UI

| Kategori | Kode | Jumlah |
|---|---|---:|
| Daya & Baterai | G01–G08 | 8 |
| Performa & Sistem | G09–G16 | 8 |
| Storage / Penyimpanan | G17–G20 | 4 |
| Layar / Display | G21–G26 | 6 |
| GPU / Grafis | G27–G30 | 4 |
| RAM / Memori | G31–G33 | 3 |
| Keyboard | G34–G37 | 4 |
| Touchpad | G38–G41 | 4 |
| WiFi / Jaringan | G42–G45 | 4 |
| Speaker / Audio | G46–G49 | 4 |

### Contoh kode pengetahuan

```python
# data/knowledge_base.py

GEJALA = {
    "G01": "Laptop tidak bisa dinyalakan sama sekali",
    "G03": "Baterai tidak terisi meski sudah dicolok charger",
    "G04": "Baterai cepat habis (tidak tahan lama)",
    # ... sampai G49
}

KERUSAKAN = {
    "K01": {
        "nama": "Baterai Rusak",
        "gejala_required": ["G03", "G04"],   # wajib dipilih semua
        "gejala_pendukung": ["G05", "G02"],  # minimal 1 dipilih
        "deskripsi": "Sel baterai mengalami penurunan kapasitas ...",
        "penyebab": ["Usia baterai terlalu lama", "..."],
        "solusi": ["Kalibrasi baterai ...", "..."],
        "rekomendasi_servis": "Ganti baterai original ...",
        "estimasi_biaya": "Rp 300.000 – Rp 800.000",
        "tingkat_urgensi": "Sedang",
    },
    # K02–K12 memiliki struktur yang sama
}
```

---

## 5. Arsitektur Program

```text
siscer-ta/
├── app.py                    # Antarmuka Streamlit + CSS + alur UI
├── engine/
│   └── forward_chaining.py   # Mesin inferensi & pengelompokan gejala
├── data/
│   └── knowledge_base.py     # Fakta (GEJALA) & aturan (KERUSAKAN)
├── requirements.txt          # streamlit>=1.50.0,<1.59.0
└── README.md
```

**Pembagian tanggung jawab:**
- `data/knowledge_base.py` → menyimpan pengetahuan pakar (data statis).
- `engine/forward_chaining.py` → memproses aturan dengan forward chaining.
- `app.py` → menangani input, session state, pemanggilan mesin, dan tampilan hasil.

Alur data:

```text
Pengguna memilih gejala (app.py)
              ↓
gejala_terpilih → diagnosa(gejala_terpilih)
              ↓
engine/forward_chaining.py membaca GEJALA & KERUSAKAN
              ↓
daftar hasil (dict) diurutkan berdasarkan confidence
              ↓
app.py menampilkan kartu hasil + 4 tab detail
```

---

## 6. Kode Inti Mesin Inferensi

```python
# engine/forward_chaining.py

def diagnosa(gejala_user: list[str]) -> list[dict]:
    hasil = []

    for kode, data in KERUSAKAN.items():
        required = data["gejala_required"]
        pendukung = data["gejala_pendukung"]

        # 1. Semua gejala required wajib ada
        required_terpenuhi = all(g in gejala_user for g in required)
        if not required_terpenuhi:
            continue

        # 2. Minimal 1 gejala pendukung harus ada
        pendukung_cocok = [g for g in pendukung if g in gejala_user]
        if len(pendukung_cocok) == 0:
            continue

        # 3. Hitung confidence
        total_gejala = len(required) + len(pendukung)
        gejala_cocok = len(required) + len(pendukung_cocok)
        confidence = round((gejala_cocok / total_gejala) * 100, 1)

        hasil.append({
            "kode": kode,
            "nama": data["nama"],
            "confidence": confidence,
            "deskripsi": data["deskripsi"],
            "penyebab": data["penyebab"],
            "solusi": data["solusi"],
            "rekomendasi_servis": data["rekomendasi_servis"],
            "estimasi_biaya": data["estimasi_biaya"],
            "tingkat_urgensi": data["tingkat_urgensi"],
        })

    # 4. Urutkan dari confidence tertinggi
    hasil.sort(key=lambda x: x["confidence"], reverse=True)
    return hasil
```

**Yang perlu dijelaskan saat presentasi:**
- `all(...)` memastikan semua gejala utama muncul (AND).
- Pengecekan `pendukung_cocok` memastikan ada minimal satu gejala pendukung (OR).
- Persentase dihitung dari jumlah gejala yang cocok dibagi total gejala aturan.
- Hasil diurutkan menurun agar kemungkinan terkuat muncul pertama.

---

## 7. Antarmuka & Alur Pengguna

1. Pengguna membuka aplikasi dan melihat sidebar informasi serta hero SISCER.
2. Gejala dikelompokkan dalam 10 kartu kategori yang bisa dibuka-tutup.
3. Pengguna mencentang gejala yang dialami (minimal 2 gejala).
4. Tombol **Jalankan Diagnosis** baru aktif setelah minimal 2 gejala dipilih.
5. Hasil ditampilkan sebagai kartu peringkat dengan confidence dan urgensi.
6. Setiap kartu memiliki 4 tab:
   - Deskripsi & Penyebab
   - Langkah Penanganan
   - Rekomendasi Servis (termasuk estimasi biaya)
   - Gejala yang Cocok
7. Tombol **Reset** menghapus semua pilihan gejala.

**Teknologi UI:**
- Streamlit (`st.container`, `st.button`, `st.checkbox`, `st.tabs`); kartu kategori lipat dibuat dari `st.container` + tombol toggle agar kompatibel dengan Streamlit 1.50+.
- CSS kustom untuk tampilan modern: palet indigo, kartu rounded, sidebar gradasi.
- Session state Streamlit untuk menyimpan status buka-tutup kategori, pilihan gejala, dan reset pilihan.

**Cuplikan validasi minimal 2 gejala dan reset:**

```python
# app.py

n = len(gejala_terpilih)
tombol = st.button(
    "Jalankan Diagnosis →",
    type="primary",
    use_container_width=True,
    disabled=(n < 2),
)

if n > 0:
    st.button("Reset", key="reset_btn", use_container_width=True,
              on_click=reset_pilihan)
```

```python
def reset_pilihan():
    # naikkan epoch agar checkbox lama ditinggalkan & di-mount ulang (unchecked)
    lama = st.session_state.get("reset_epoch", 0)
    st.session_state["reset_epoch"] = lama + 1
    for kode in semua_kode_gejala:
        st.session_state.pop(f"{kode}_{lama}", None)
```

---

## 8. Skenario Demo

### Demo 1 — Satu kerusakan
Pilih:
- `G03` Baterai tidak terisi meski sudah dicolok charger
- `G04` Baterai cepat habis (tidak tahan lama)
- `G05` Indikator baterai tidak muncul / tidak terdeteksi

Hasil:
- **Baterai Rusak — 75.0% — urgensi Sedang**
- Perhitungan: 3 gejala cocok dari 4 total gejala aturan K01 → `3/4 × 100% = 75%`.

### Demo 2 — Dua kerusakan lintas kategori
Pilih:
- `G17` File sering corrupt atau hilang
- `G18` Muncul pesan error disk / bad sector
- `G21` Layar blank / tidak menampilkan gambar
- `G22` Layar berkedip-kedip (flicker)

Hasil:
- **Storage / HDD / SSD Rusak — 40.0% — urgensi Sangat Tinggi**
  (G18 wajib + G17 pendukung = 2 dari 5 gejala aturan)
- **Layar Rusak — 33.3% — urgensi Tinggi**
  (G21 wajib + G22 pendukung = 2 dari 6 gejala aturan)

Poin yang ditunjukkan: sistem bisa mengembalikan lebih dari satu kemungkinan dan mengurutkannya berdasarkan confidence.

### Demo 3 — Tidak ada aturan yang cocok
Pilih `G05` dan `G07` (tidak memenuhi required kerusakan mana pun).

Hasil: pesan **“Tidak ada kerusakan yang teridentifikasi”**. Sistem tidak memaksakan kesimpulan tanpa bukti yang cukup.

---

## 9. Kelebihan & Keterbatasan

**Kelebihan:**
- Transparan: aturan dan perhitungan bisa dijelaskan.
- Deterministik: input yang sama menghasilkan output yang sama.
- Mudah diperluas: tambah gejala/kerusakan cukup mengubah basis pengetahuan.
- Memberi penjelasan lengkap (penyebab, solusi, biaya, urgensi), bukan hanya label.

**Keterbatasan:**
- Pengetahuan masih statis dan bergantung pada validasi pakar.
- Belum memakai pembobotan gejala (semua gejala dianggap setara dalam confidence).
- Belum menangani ketidakpastian probabilistik seperti Certainty Factor/Naive Bayes.
- Bukan pengganti pemeriksaan langsung teknisi.

**Peluang pengembangan:**
- Bobot gejala atau metode Certainty Factor/Dempster-Shafer.
- Basis data riwayat diagnosis pengguna.
- Mode admin untuk mengelola basis pengetahuan.
- Ekspor hasil diagnosis ke PDF.
- Validasi aturan bersama teknisi.

---

## 10. Pertanyaan yang Mungkin Ditanyakan

**Kenapa memakai Forward Chaining?**
Karena alurnya natural: pengguna memasukkan fakta berupa gejala, lalu sistem mencari aturan yang cocok untuk menarik kesimpulan. Cocok untuk sistem pakar berbasis aturan yang harus mudah dijelaskan.

**Apa bedanya gejala required dan pendukung?**
Required adalah syarat mutlak—semua harus dipilih. Pendukung adalah penguat—minimal satu harus dipilih agar kerusakan dianggap terpenuhi.

**Kenapa minimal 2 gejala?**
Satu gejala biasanya terlalu umum dan bisa mengarah ke banyak kemungkinan. Minimal dua gejala membuat input lebih bermakna untuk diagnosis awal.

**Kenapa confidence bisa di bawah 100%?**
Karena tidak semua gejala pendukung aturan terpenuhi. Confidence menunjukkan proporsi gejala aturan yang cocok dengan input pengguna.

**Bagaimana jika tidak ada hasil?**
Sistem menampilkan pesan bahwa tidak ada kerusakan yang teridentifikasi, lalu menyarankan memilih gejala lebih spesifik atau membawa laptop ke teknisi. Ini menghindari diagnosis palsu.

**Bagaimana menambah jenis kerusakan baru?**
Tambahkan gejala baru di `GEJALA` bila diperlukan, lalu tambahkan entri baru di `KERUSAKAN` dengan struktur yang sama. Mesin forward chaining akan otomatis memprosesnya.

**Apa itu tingkat urgensi?**
Penanda prioritas penanganan pada basis pengetahuan: Rendah, Sedang, Tinggi, atau Sangat Tinggi.

---

## 11. Ringkasan Slide (urutan presentasi)

1. **Judul:** SISCER — Sistem Pakar Diagnosis Kerusakan Laptop
2. **Latar belakang:** pengguna awam sulit menentukan kerusakan laptop dari gejala
3. **Solusi:** aplikasi diagnosis awal berbasis aturan pakar
4. **Metode:** Forward Chaining (gejala → aturan → kemungkinan kerusakan)
5. **Basis pengetahuan:** 49 gejala, 12 kerusakan, 10 kategori + tabel aturan
6. **Arsitektur:** `app.py`, `engine/`, `data/`
7. **Kode inti:** fungsi `diagnosa()` + rumus confidence
8. **Alur aplikasi & demo:** pilih minimal 2 gejala → jalankan → baca hasil
9. **Kelebihan, keterbatasan, pengembangan**
10. **Kesimpulan & terima kasih**

**Kalimat penutup yang bisa dipakai:**
“SISCER membantu pengguna melakukan diagnosis awal kerusakan laptop secara sistematis dan transparan. Dengan forward chaining dan basis pengetahuan yang mudah diperluas, sistem tidak hanya memberikan kemungkinan kerusakan, tetapi juga alasan, langkah penanganan, dan rekomendasi servis.”

---

## 12. Checklist Sebelum Presentasi

- [ ] Server berjalan: `.venv/bin/streamlit run app.py`
- [ ] Buka `http://localhost:8501` dan refresh browser
- [ ] Siapkan demo `G03 + G04 + G05`
- [ ] Siapkan demo `G17 + G18 + G21 + G22`
- [ ] Siapkan penjelasan batas minimal 2 gejala
- [ ] Siapkan jawaban “kenapa tidak ada hasil?” dengan contoh `G05 + G07`
- [ ] Tampilkan file `engine/forward_chaining.py` bagian fungsi `diagnosa`
- [ ] Tampilkan file `data/knowledge_base.py` bagian `K01` dan tabel aturan
