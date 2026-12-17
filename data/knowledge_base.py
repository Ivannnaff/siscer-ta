# ============================================================
# KNOWLEDGE BASE - Sistem Pakar Diagnosis Kerusakan Laptop
# Metode: Forward Chaining (Reasoning)
# ============================================================

# Daftar semua gejala yang bisa dipilih user
GEJALA = {
    # Daya & Baterai
    "G01": "Laptop tidak bisa dinyalakan sama sekali",
    "G02": "Laptop mati sendiri secara tiba-tiba",
    "G03": "Baterai tidak terisi meski sudah dicolok charger",
    "G04": "Baterai cepat habis (tidak tahan lama)",
    "G05": "Indikator baterai tidak muncul / tidak terdeteksi",
    "G06": "Charger tidak terdeteksi oleh laptop",
    "G07": "Kabel charger terasa longgar / mudah lepas",
    "G08": "Adaptor charger terasa sangat panas",

    # Performa & Sistem
    "G09": "Laptop terasa sangat lambat / lemot",
    "G10": "Laptop sering freeze atau hang",
    "G11": "Muncul Blue Screen of Death (BSOD)",
    "G12": "Laptop restart sendiri berulang kali",
    "G13": "Loading sistem operasi sangat lama",
    "G14": "Aplikasi sering crash / tidak merespons",
    "G15": "Laptop terasa sangat panas (overheat)",
    "G16": "Kipas laptop berbunyi keras / tidak berputar",

    # Storage
    "G17": "File sering corrupt atau hilang",
    "G18": "Muncul pesan error disk / bad sector",
    "G19": "Proses copy file sangat lambat",
    "G20": "Laptop tidak bisa booting (gagal masuk OS)",

    # Layar
    "G21": "Layar blank / tidak menampilkan gambar",
    "G22": "Layar berkedip-kedip (flicker)",
    "G23": "Ada garis horizontal atau vertikal di layar",
    "G24": "Layar retak atau pecah",
    "G25": "Warna layar tidak normal / ada bercak",
    "G26": "Separuh layar gelap atau mati",

    # GPU / Grafis
    "G27": "Muncul artefak / noise visual di layar",
    "G28": "Game atau aplikasi grafis sering crash",
    "G29": "Driver grafis sering error",
    "G30": "Resolusi tidak bisa diubah ke normal",

    # RAM
    "G31": "Laptop sering freeze saat multitasking",
    "G32": "RAM tidak terbaca sesuai kapasitas aslinya",
    "G33": "Bunyi beep berulang saat laptop dinyalakan",

    # Keyboard
    "G34": "Beberapa tombol keyboard tidak berfungsi",
    "G35": "Tombol keyboard terasa keras / macet",
    "G36": "Karakter yang muncul tidak sesuai tombol",
    "G37": "Keyboard mengetik sendiri tanpa ditekan",

    # Touchpad
    "G38": "Touchpad tidak merespons sama sekali",
    "G39": "Kursor bergerak sendiri / loncat-loncat",
    "G40": "Klik touchpad tidak berfungsi",
    "G41": "Scroll touchpad tidak berfungsi",

    # WiFi / Jaringan
    "G42": "WiFi tidak terdeteksi / tidak ada jaringan",
    "G43": "WiFi sering putus-putus",
    "G44": "Kecepatan internet sangat lambat",
    "G45": "Tidak bisa connect meski password benar",

    # Speaker / Audio
    "G46": "Tidak ada suara sama sekali",
    "G47": "Suara terdengar pecah atau mendengung",
    "G48": "Volume tidak bisa diatur",
    "G49": "Speaker terdeteksi tapi tidak ada suara",
}


# Daftar kerusakan beserta aturan (rule), penjelasan, solusi, dan rekomendasi servis
KERUSAKAN = {
    "K01": {
        "nama": "Baterai Rusak",
        "gejala_required": ["G03", "G04"],        # harus ada keduanya
        "gejala_pendukung": ["G05", "G02"],        # minimal 1 dari ini
        "deskripsi": "Sel baterai mengalami penurunan kapasitas atau kerusakan internal sehingga tidak mampu menyimpan dan mengalirkan daya dengan normal.",
        "penyebab": [
            "Usia baterai sudah terlalu lama (>2 tahun pemakaian intensif)",
            "Kebiasaan mengisi daya hingga 100% terus-menerus",
            "Laptop sering digunakan sambil dicharge dalam waktu lama",
            "Baterai terkena panas berlebih secara terus-menerus",
        ],
        "solusi": [
            "Kalibrasi baterai: kosongkan hingga 0% lalu charge hingga 100% tanpa interupsi",
            "Gunakan laptop dengan baterai di kisaran 20%-80% untuk memperpanjang umur",
            "Jika kalibrasi tidak membantu, ganti baterai baru",
        ],
        "rekomendasi_servis": "Ganti baterai original atau compatible di service center resmi merek laptop Anda.",
        "estimasi_biaya": "Rp 300.000 – Rp 800.000 (tergantung merek dan kapasitas baterai)",
        "tingkat_urgensi": "Sedang",
    },

    "K02": {
        "nama": "Charger / Adaptor Rusak",
        "gejala_required": ["G06"],
        "gejala_pendukung": ["G07", "G08", "G03"],
        "deskripsi": "Adaptor charger tidak mampu mengirimkan daya ke laptop secara normal, bisa disebabkan kerusakan pada kabel, konektor, atau komponen internal adaptor.",
        "penyebab": [
            "Kabel charger tertekuk atau terjepit dalam waktu lama",
            "Konektor DC jack pada laptop longgar atau rusak",
            "Komponen internal adaptor terbakar akibat lonjakan listrik",
            "Charger tidak original sehingga tidak kompatibel",
        ],
        "solusi": [
            "Coba charger lain dengan spesifikasi sama untuk memastikan masalah ada di charger",
            "Periksa kondisi fisik kabel dan konektor",
            "Jika adaptor panas berlebih, segera hentikan penggunaan (risiko kebakaran)",
            "Ganti dengan charger original merek laptop",
        ],
        "rekomendasi_servis": "Ganti charger original di toko resmi atau service center. Jangan gunakan charger KW untuk menghindari kerusakan motherboard.",
        "estimasi_biaya": "Rp 150.000 – Rp 500.000 (charger original)",
        "tingkat_urgensi": "Tinggi",
    },

    "K03": {
        "nama": "Overheat (Panas Berlebih)",
        "gejala_required": ["G15"],
        "gejala_pendukung": ["G02", "G12", "G16", "G09"],
        "deskripsi": "Suhu prosesor atau komponen internal laptop melebihi batas normal sehingga sistem melakukan throttling atau shutdown paksa untuk mencegah kerusakan.",
        "penyebab": [
            "Pasta thermal (thermal paste) pada prosesor sudah mengering",
            "Kipas pendingin tersumbat debu atau rusak",
            "Ventilasi laptop terhalang (digunakan di atas kasur/bantal)",
            "Prosesor bekerja terlalu berat tanpa pendinginan memadai",
        ],
        "solusi": [
            "Bersihkan ventilasi dengan blower/udara bertekanan",
            "Gunakan laptop di permukaan keras dan datar",
            "Tambahkan cooling pad eksternal",
            "Ganti thermal paste prosesor (disarankan tiap 1-2 tahun)",
        ],
        "rekomendasi_servis": "Bawa ke teknisi untuk pembersihan debu menyeluruh dan penggantian thermal paste.",
        "estimasi_biaya": "Rp 100.000 – Rp 250.000 (servis pembersihan + thermal paste)",
        "tingkat_urgensi": "Tinggi",
    },

    "K04": {
        "nama": "RAM Bermasalah",
        "gejala_required": ["G11"],
        "gejala_pendukung": ["G10", "G31", "G32", "G33"],
        "deskripsi": "Modul RAM mengalami kerusakan fisik, kotor pada konektor, atau tidak terpasang dengan benar sehingga sistem tidak dapat membaca memori secara normal.",
        "penyebab": [
            "Konektor RAM kotor atau berkarat",
            "RAM tidak terpasang sempurna di slot",
            "Modul RAM rusak akibat lonjakan listrik atau benturan",
            "RAM tidak kompatibel dengan motherboard",
        ],
        "solusi": [
            "Bersihkan konektor RAM dengan penghapus pensil (karet)",
            "Lepas dan pasang kembali RAM dengan benar",
            "Uji dengan menjalankan satu stick RAM jika ada dua",
            "Ganti modul RAM yang rusak",
        ],
        "rekomendasi_servis": "Lakukan pengecekan RAM dengan tools seperti MemTest86. Jika rusak, ganti RAM di toko komputer.",
        "estimasi_biaya": "Rp 200.000 – Rp 600.000 (RAM 8GB DDR4, tergantung merek)",
        "tingkat_urgensi": "Tinggi",
    },

    "K05": {
        "nama": "Storage / HDD / SSD Rusak",
        "gejala_required": ["G18"],
        "gejala_pendukung": ["G17", "G19", "G20", "G13"],
        "deskripsi": "Media penyimpanan mengalami bad sector, kerusakan fisik, atau degradasi performa sehingga data tidak dapat dibaca/ditulis dengan normal.",
        "penyebab": [
            "HDD terkena benturan atau getaran keras",
            "SSD sudah mencapai batas tulis (write endurance)",
            "Laptop sering dimatikan paksa (tanpa shutdown normal)",
            "Usia pemakaian sudah lama (HDD >4 tahun, SSD >5 tahun)",
        ],
        "solusi": [
            "Backup data segera sebelum kerusakan bertambah parah",
            "Jalankan CHKDSK (Windows) atau Disk Utility (Mac) untuk memperbaiki bad sector ringan",
            "Jika SSD, cek health dengan CrystalDiskInfo",
            "Ganti storage baru jika sudah kritis",
        ],
        "rekomendasi_servis": "Segera backup data! Bawa ke teknisi untuk cloning data ke storage baru sebelum storage lama benar-benar mati.",
        "estimasi_biaya": "Rp 300.000 – Rp 1.200.000 (SSD 256GB–512GB) + jasa kloning Rp 100.000–200.000",
        "tingkat_urgensi": "Sangat Tinggi",
    },

    "K06": {
        "nama": "Layar Rusak",
        "gejala_required": ["G21"],
        "gejala_pendukung": ["G22", "G23", "G24", "G25", "G26"],
        "deskripsi": "Panel layar LCD/LED mengalami kerusakan fisik atau elektronik, termasuk backlight mati, kabel fleksibel putus, atau panel retak.",
        "penyebab": [
            "Layar terkena tekanan fisik atau benturan",
            "Kabel fleksibel layar longgar atau putus",
            "Backlight LED mati",
            "Inverter layar rusak (laptop lama)",
        ],
        "solusi": [
            "Hubungkan laptop ke monitor eksternal untuk memastikan masalah ada di layar",
            "Periksa kabel fleksibel di engsel laptop",
            "Jika layar retak, harus diganti panel baru",
        ],
        "rekomendasi_servis": "Penggantian panel layar harus dilakukan oleh teknisi berpengalaman. Pastikan menggunakan panel original atau compatible berkualitas.",
        "estimasi_biaya": "Rp 500.000 – Rp 2.500.000 (tergantung ukuran dan resolusi layar)",
        "tingkat_urgensi": "Tinggi",
    },

    "K07": {
        "nama": "GPU / Kartu Grafis Bermasalah",
        "gejala_required": ["G27"],
        "gejala_pendukung": ["G28", "G29", "G30", "G25"],
        "deskripsi": "Unit pemroses grafis mengalami overheating, kerusakan VRAM, atau driver corruption sehingga output visual tidak normal.",
        "penyebab": [
            "GPU terlalu panas akibat thermal paste kering",
            "Driver grafis corrupt atau tidak kompatibel",
            "GPU solder reflow bermasalah (laptop lama)",
            "Penggunaan gaming berat tanpa pendinginan memadai",
        ],
        "solusi": [
            "Update atau reinstall driver grafis dari situs resmi",
            "Rollback driver ke versi sebelumnya jika masalah muncul setelah update",
            "Ganti thermal paste GPU",
            "Jika GPU dedicated, bisa dinonaktifkan dan gunakan GPU integrated",
        ],
        "rekomendasi_servis": "Bawa ke service center untuk pengecekan GPU mendalam. Kerusakan GPU hardware biasanya memerlukan penggantian motherboard.",
        "estimasi_biaya": "Rp 200.000 – Rp 500.000 (servis/reflow) atau Rp 1.500.000+ (ganti motherboard)",
        "tingkat_urgensi": "Tinggi",
    },

    "K08": {
        "nama": "Keyboard Rusak",
        "gejala_required": ["G34"],
        "gejala_pendukung": ["G35", "G36", "G37"],
        "deskripsi": "Komponen keyboard mengalami kerusakan mekanik, elektronik, atau konektor sehingga input dari pengguna tidak terbaca dengan benar.",
        "penyebab": [
            "Keyboard terkena cairan (minuman tumpah)",
            "Debu atau kotoran menumpuk di bawah tombol",
            "Konektor keyboard ke motherboard longgar",
            "Tombol aus akibat pemakaian lama",
        ],
        "solusi": [
            "Bersihkan keyboard dengan kuas dan udara bertekanan",
            "Jika terkena cairan, segera matikan laptop dan keringkan",
            "Periksa koneksi kabel keyboard ke motherboard",
            "Gunakan keyboard eksternal sementara",
            "Ganti keyboard baru jika sudah tidak bisa diperbaiki",
        ],
        "rekomendasi_servis": "Penggantian keyboard laptop biasanya memerlukan pembongkaran. Bawa ke teknisi atau service center.",
        "estimasi_biaya": "Rp 150.000 – Rp 450.000 (tergantung merek dan model laptop)",
        "tingkat_urgensi": "Sedang",
    },

    "K09": {
        "nama": "Touchpad Rusak",
        "gejala_required": ["G38"],
        "gejala_pendukung": ["G39", "G40", "G41"],
        "deskripsi": "Touchpad tidak merespons input sentuhan atau memberikan respons yang tidak akurat akibat kerusakan sensor, driver, atau koneksi.",
        "penyebab": [
            "Driver touchpad corrupt atau tidak terinstal",
            "Touchpad dinonaktifkan secara tidak sengaja (Fn + F key)",
            "Konektor touchpad ke motherboard longgar",
            "Kerusakan fisik pada sensor touchpad",
        ],
        "solusi": [
            "Periksa apakah touchpad dinonaktifkan via tombol Fn",
            "Update atau reinstall driver touchpad",
            "Periksa Device Manager untuk error",
            "Gunakan mouse eksternal sementara",
        ],
        "rekomendasi_servis": "Jika masalah bukan driver, bawa ke teknisi untuk pengecekan koneksi atau penggantian touchpad.",
        "estimasi_biaya": "Rp 100.000 – Rp 300.000 (penggantian touchpad)",
        "tingkat_urgensi": "Rendah",
    },

    "K10": {
        "nama": "WiFi / Kartu Jaringan Bermasalah",
        "gejala_required": ["G42"],
        "gejala_pendukung": ["G43", "G44", "G45"],
        "deskripsi": "Modul WiFi tidak dapat mendeteksi atau mempertahankan koneksi jaringan nirkabel akibat kerusakan hardware atau driver.",
        "penyebab": [
            "Driver WiFi corrupt atau kedaluwarsa",
            "Kartu WiFi (mini PCIe/M.2) longgar dari slot",
            "Antena WiFi internal putus atau terlepas",
            "WiFi dinonaktifkan via hardware switch atau BIOS",
        ],
        "solusi": [
            "Update atau reinstall driver WiFi",
            "Aktifkan WiFi via hardware switch (jika ada) atau Device Manager",
            "Restart router dan laptop",
            "Gunakan USB WiFi adapter sebagai alternatif",
        ],
        "rekomendasi_servis": "Jika driver sudah benar tapi masih bermasalah, bawa ke teknisi untuk pengecekan kartu WiFi internal.",
        "estimasi_biaya": "Rp 100.000 – Rp 300.000 (ganti kartu WiFi) atau Rp 100.000–200.000 (USB WiFi adapter)",
        "tingkat_urgensi": "Sedang",
    },

    "K11": {
        "nama": "Speaker / Audio Bermasalah",
        "gejala_required": ["G46"],
        "gejala_pendukung": ["G47", "G48", "G49"],
        "deskripsi": "Komponen audio tidak menghasilkan suara atau menghasilkan suara yang tidak normal akibat kerusakan hardware speaker atau driver audio.",
        "penyebab": [
            "Driver audio corrupt atau tidak terinstal",
            "Speaker fisik rusak (sobek atau terbakar)",
            "Koneksi kabel speaker ke motherboard longgar",
            "Pengaturan audio di-mute atau volume sangat rendah",
        ],
        "solusi": [
            "Periksa pengaturan volume dan pastikan tidak di-mute",
            "Update atau reinstall driver audio",
            "Coba headphone/earphone untuk memastikan masalah ada di speaker",
            "Gunakan speaker eksternal sebagai alternatif",
        ],
        "rekomendasi_servis": "Penggantian speaker internal memerlukan pembongkaran laptop. Bawa ke teknisi jika solusi software tidak berhasil.",
        "estimasi_biaya": "Rp 100.000 – Rp 350.000 (ganti speaker internal)",
        "tingkat_urgensi": "Rendah",
    },

    "K12": {
        "nama": "Motherboard Bermasalah",
        "gejala_required": ["G01"],
        "gejala_pendukung": ["G33", "G11", "G12", "G20"],
        "deskripsi": "Papan induk mengalami kerusakan pada komponen-komponen kritis seperti chipset, jalur daya, atau IC controller sehingga sistem tidak berfungsi sama sekali.",
        "penyebab": [
            "Korsleting akibat cairan masuk ke laptop",
            "Lonjakan tegangan listrik",
            "Komponen elektronik terbakar akibat overheat kronis",
            "Benturan fisik keras pada laptop",
        ],
        "solusi": [
            "Pastikan bukan masalah daya (coba charger lain, lepas baterai)",
            "Lakukan hard reset (tahan tombol power 30 detik)",
            "Periksa apakah ada komponen yang terbakar secara visual",
        ],
        "rekomendasi_servis": "Kerusakan motherboard adalah yang paling serius dan mahal. Bawa ke service center resmi untuk diagnosa mendalam. Pertimbangkan biaya servis vs harga laptop baru.",
        "estimasi_biaya": "Rp 500.000 – Rp 3.000.000+ (tergantung jenis kerusakan dan model laptop)",
        "tingkat_urgensi": "Sangat Tinggi",
    },
}
