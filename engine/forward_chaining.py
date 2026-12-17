# ============================================================
# FORWARD CHAINING ENGINE
# Sistem Pakar Diagnosis Kerusakan Laptop - SISCER
# ============================================================

from data.knowledge_base import KERUSAKAN, GEJALA


def diagnosa(gejala_user: list[str]) -> list[dict]:
    """
    Menjalankan inferensi forward chaining berdasarkan gejala yang dipilih user.

    Aturan pencocokan:
    - Semua gejala_required harus ada pada input user
    - Minimal 1 gejala_pendukung harus ada pada input user
    - Confidence dihitung dari persentase gejala yang cocok terhadap total gejala kerusakan

    Returns:
        List hasil diagnosis, diurutkan dari confidence tertinggi.
    """
    hasil = []

    for kode, data in KERUSAKAN.items():
        required = data["gejala_required"]
        pendukung = data["gejala_pendukung"]

        # Cek apakah semua gejala required terpenuhi
        required_terpenuhi = all(g in gejala_user for g in required)
        if not required_terpenuhi:
            continue

        # Cek apakah minimal 1 gejala pendukung terpenuhi
        pendukung_cocok = [g for g in pendukung if g in gejala_user]
        if len(pendukung_cocok) == 0:
            continue

        # Hitung confidence score
        total_gejala = len(required) + len(pendukung)
        gejala_cocok = len(required) + len(pendukung_cocok)
        confidence = round((gejala_cocok / total_gejala) * 100, 1)

        # Kumpulkan nama gejala yang cocok
        gejala_matched = {
            "required": [GEJALA[g] for g in required],
            "pendukung": [GEJALA[g] for g in pendukung_cocok],
        }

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
            "gejala_matched": gejala_matched,
        })

    # Urutkan dari confidence tertinggi
    hasil.sort(key=lambda x: x["confidence"], reverse=True)
    return hasil


def get_semua_gejala() -> dict[str, str]:
    """Mengembalikan semua gejala yang tersedia."""
    return GEJALA


def get_gejala_by_kategori() -> dict[str, dict]:
    """Mengelompokkan gejala berdasarkan kategori untuk tampilan UI."""
    kategori = {
        "⚡ Daya & Baterai": {
            "G01": GEJALA["G01"],
            "G02": GEJALA["G02"],
            "G03": GEJALA["G03"],
            "G04": GEJALA["G04"],
            "G05": GEJALA["G05"],
            "G06": GEJALA["G06"],
            "G07": GEJALA["G07"],
            "G08": GEJALA["G08"],
        },
        "🖥️ Performa & Sistem": {
            "G09": GEJALA["G09"],
            "G10": GEJALA["G10"],
            "G11": GEJALA["G11"],
            "G12": GEJALA["G12"],
            "G13": GEJALA["G13"],
            "G14": GEJALA["G14"],
            "G15": GEJALA["G15"],
            "G16": GEJALA["G16"],
        },
        "💾 Storage / Penyimpanan": {
            "G17": GEJALA["G17"],
            "G18": GEJALA["G18"],
            "G19": GEJALA["G19"],
            "G20": GEJALA["G20"],
        },
        "🖼️ Layar / Display": {
            "G21": GEJALA["G21"],
            "G22": GEJALA["G22"],
            "G23": GEJALA["G23"],
            "G24": GEJALA["G24"],
            "G25": GEJALA["G25"],
            "G26": GEJALA["G26"],
        },
        "🎮 GPU / Grafis": {
            "G27": GEJALA["G27"],
            "G28": GEJALA["G28"],
            "G29": GEJALA["G29"],
            "G30": GEJALA["G30"],
        },
        "🧠 RAM / Memori": {
            "G31": GEJALA["G31"],
            "G32": GEJALA["G32"],
            "G33": GEJALA["G33"],
        },
        "⌨️ Keyboard": {
            "G34": GEJALA["G34"],
            "G35": GEJALA["G35"],
            "G36": GEJALA["G36"],
            "G37": GEJALA["G37"],
        },
        "🖱️ Touchpad": {
            "G38": GEJALA["G38"],
            "G39": GEJALA["G39"],
            "G40": GEJALA["G40"],
            "G41": GEJALA["G41"],
        },
        "📶 WiFi / Jaringan": {
            "G42": GEJALA["G42"],
            "G43": GEJALA["G43"],
            "G44": GEJALA["G44"],
            "G45": GEJALA["G45"],
        },
        "🔊 Speaker / Audio": {
            "G46": GEJALA["G46"],
            "G47": GEJALA["G47"],
            "G48": GEJALA["G48"],
            "G49": GEJALA["G49"],
        },
    }
    return kategori
