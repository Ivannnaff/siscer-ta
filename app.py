# ============================================================
# SISCER - Sistem Pakar Diagnosis Kerusakan Laptop
# Metode: Forward Chaining (Reasoning)
# UI: Modern clean colorful (rounded, soft shadow, indigo accent)
# ============================================================

import re

import streamlit as st
from engine.forward_chaining import diagnosa, get_gejala_by_kategori

st.set_page_config(
    page_title="Diagnosis Kerusakan Laptop",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ======================================================
# DESIGN SYSTEM — MODERN CLEAN COLORFUL
# ======================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root{
    --bg:#F5F6FB;
    --surface:#FFFFFF;
    --ink:#1B1F2A;
    --muted:#6B7280;
    --border:#E5E8F0;
    --primary:#5B5BD6;
    --primary-dark:#4F46E5;
    --accent:#14B8A6;
    --shadow-sm:0 1px 2px rgba(17,24,39,.05);
    --shadow:0 10px 30px rgba(23,23,60,.08);
}

html, body, .stApp, [data-testid="stAppViewContainer"]{
    background-color:var(--bg) !important;
    color:var(--ink);
    font-family:'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
}
[data-testid="stHeader"]{ background:transparent !important; }
footer{ display:none !important; }

/* tombol buka/tutup sidebar tetap terlihat & bisa diklik */
[data-testid="stExpandSidebarButton"]{
    background:#fff !important;
    border:1px solid var(--border) !important;
    border-radius:10px !important;
    box-shadow:var(--shadow-sm) !important;
    width:36px !important;
    height:36px !important;
}
[data-testid="stExpandSidebarButton"]:hover{ background:#EEF2FF !important; }
[data-testid="stExpandSidebarButton"] *{ color:var(--primary) !important; }
[data-testid="stSidebarCollapseButton"] button{
    background:rgba(255,255,255,.08) !important;
    border-radius:9px !important;
}
[data-testid="stSidebarCollapseButton"] button *{ color:#E0E7FF !important; }

.block-container{
    padding-top:4.2rem !important;
    padding-bottom:4rem !important;
    max-width:1150px;
}

/* ============ SIDEBAR ============ */
[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#1E1B4B 0%,#312E81 55%,#3730A3 100%) !important;
    border-right:none !important;
}
[data-testid="stSidebarContent"]{ background:transparent !important; }
[data-testid="stSidebar"]{ color:#E0E7FF; }
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li{ color:#E0E7FF !important; }

.side-logo{
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:1.9rem;
    font-weight:800;
    line-height:1;
    letter-spacing:-0.02em;
    color:#fff !important;
    display:inline-block;
}
.side-tag{
    margin-top:.55rem;
    font-weight:500;
    font-size:.88rem;
    line-height:1.4;
    color:#C7D2FE !important;
}
.side-stats{ display:flex; gap:.6rem; margin:1.1rem 0; }
.stat{
    flex:1;
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.16);
    border-radius:14px;
    padding:.6rem .7rem;
}
.stat-num{
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:1.45rem;
    font-weight:800;
    line-height:1;
    color:#fff !important;
}
.stat-label{
    font-size:.6rem;
    font-weight:600;
    letter-spacing:.06em;
    margin-top:.25rem;
    color:#C7D2FE !important;
}

.side-block{
    background:rgba(255,255,255,.07);
    border:1px solid rgba(255,255,255,.14);
    border-radius:14px;
    padding:.9rem 1rem;
    margin:1rem 0;
}
.side-h{
    font-size:.7rem;
    font-weight:700;
    letter-spacing:.09em;
    text-transform:uppercase;
    margin-bottom:.55rem;
    color:#A5B4FC !important;
}
.side-list{
    margin:0;
    padding-left:1.1rem;
    font-size:.85rem;
    line-height:1.6;
    color:#E0E7FF !important;
}
.side-list li{ margin-bottom:.25rem; }
.side-note{
    font-size:.72rem;
    line-height:1.5;
    border-top:1px solid rgba(255,255,255,.12);
    padding-top:.8rem;
    margin-top:1.2rem;
    color:#A5B4FC !important;
}

/* ============ HERO ============ */
.hero{
    background:linear-gradient(135deg,#FFFFFF 50%,#EEF2FF 100%);
    border:1px solid var(--border);
    border-radius:22px;
    box-shadow:var(--shadow);
    padding:2rem 2.2rem;
    margin-bottom:1.4rem;
}
.hero-kicker{
    display:inline-block;
    background:#EEF2FF;
    color:var(--primary);
    padding:.3rem .7rem;
    border-radius:999px;
    font-size:.68rem;
    font-weight:700;
    letter-spacing:.1em;
    text-transform:uppercase;
    margin-bottom:1rem;
}
.hero-title{
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:clamp(1.9rem, 4.5vw, 3rem);
    font-weight:800;
    line-height:1.05;
    letter-spacing:-0.03em;
    margin:0 0 .9rem 0;
    color:var(--ink);
}
.hero-title .hl{
    background:linear-gradient(135deg,#6366F1,#8B5CF6);
    color:#fff;
    padding:0 .3rem;
    border-radius:12px;
    display:inline-block;
    box-shadow:0 10px 24px rgba(99,102,241,.30);
}
.hero-sub{ font-size:.97rem; max-width:62ch; color:var(--muted); line-height:1.6; }

/* ============ STEP INDICATOR ============ */
.steps{ display:flex; flex-wrap:wrap; align-items:center; gap:.5rem; margin-bottom:1.6rem; }
.step{
    display:flex;
    align-items:center;
    gap:.5rem;
    background:#fff;
    border:1px solid var(--border);
    border-radius:999px;
    padding:.4rem .85rem .4rem .45rem;
    font-weight:600;
    font-size:.8rem;
    color:#475569;
    box-shadow:var(--shadow-sm);
}
.step .num{
    display:inline-flex;
    align-items:center;
    justify-content:center;
    font-family:'Plus Jakarta Sans', sans-serif;
    background:#EEF2FF;
    color:var(--primary);
    border-radius:999px;
    padding:.15rem .5rem;
    font-size:.72rem;
    font-weight:700;
}
.step-active{
    background:var(--primary);
    color:#fff;
    border-color:var(--primary);
    box-shadow:0 6px 16px rgba(99,102,241,.28);
}
.step-active .num{ background:rgba(255,255,255,.22); color:#fff; }
.step-arrow{ color:#94A3B8; font-weight:700; font-size:1rem; }

/* ============ SECTION TITLE ============ */
.section-title{
    display:flex;
    align-items:center;
    gap:.65rem;
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:1.3rem;
    font-weight:800;
    letter-spacing:-0.02em;
    text-transform:none;
    margin:.8rem 0 1rem 0;
    color:var(--ink);
}
.section-title .tag{
    background:#EEF2FF;
    color:var(--primary);
    border:none;
    border-radius:999px;
    padding:.15rem .6rem;
    font-size:.78rem;
    font-weight:700;
}

/* ============ KATEGORI (kartu lipat) ============ */
[data-testid="stVerticalBlock"][class*="st-key-cat_card_"]{
    background:var(--surface) !important;
    border:1px solid var(--border) !important;
    border-radius:16px !important;
    box-shadow:var(--shadow) !important;
    padding:.4rem .55rem !important;
    margin-bottom:1rem;
    gap:.35rem !important;
}
[data-testid="stVerticalBlock"][class*="st-key-cat_card_"] [data-testid="stButton"] button{
    background:transparent !important;
    color:var(--ink) !important;
    border:none !important;
    box-shadow:none !important;
    border-radius:10px !important;
    font-weight:600 !important;
    font-size:.9rem !important;
    text-transform:none !important;
    letter-spacing:normal !important;
    padding:.55rem .6rem !important;
    justify-content:flex-start !important;
    transition:background-color .12s ease, color .12s ease;
}
[data-testid="stVerticalBlock"][class*="st-key-cat_card_"] [data-testid="stButton"] button:hover{
    background:#EEF2FF !important;
    color:var(--primary) !important;
    transform:none !important;
    filter:none !important;
}
[data-testid="stVerticalBlock"][class*="st-key-cat_card_"] [data-testid="stButton"] button:active{
    transform:none !important;
}
[data-testid="stVerticalBlock"][class*="st-key-cat_card_"] [data-testid="stButton"] button > div{
    width:100%;
}

.cat-count{
    font-size:.76rem;
    font-weight:600;
    color:var(--muted);
    margin-bottom:.5rem;
}

/* ============ CHECKBOX ============ */
[data-testid="stCheckbox"]{
    border:1px solid #E7EAF2;
    border-radius:10px;
    background:#fff;
    padding:.35rem .6rem;
    margin-bottom:.4rem;
    transition:background-color .12s ease, border-color .12s ease;
}
[data-testid="stCheckbox"]:hover{ background:#F5F7FF; border-color:#C7D2FE; }
[data-testid="stCheckbox"]:has(input:checked){ background:#EEF2FF; border-color:#C7D2FE; }
[data-testid="stCheckbox"] label{ font-size:.88rem; }
[data-testid="stCheckbox"] [data-baseweb="checkbox"] > div:first-of-type{
    border:2px solid #C7CCDA !important;
    border-radius:5px !important;
    background-color:#fff !important;
}
[data-testid="stCheckbox"] [data-baseweb="checkbox"]:has(input:checked) > div:first-of-type{
    background-color:var(--primary) !important;
    border-color:var(--primary) !important;
}
[data-testid="stCheckbox"] [data-testid="stMarkdownContainer"] p{
    color:var(--ink) !important;
    font-weight:500;
}

/* ============ STATUS STRIP ============ */
.status-strip{
    border-radius:14px;
    padding:.8rem 1rem;
    font-weight:600;
    font-size:.9rem;
    border:1px solid transparent;
    margin-bottom:.5rem;
}
.status-empty{ background:#FEF3C7; color:#92400E; border-color:#FDE68A; }
.status-one{ background:#FFEDD5; color:#9A3412; border-color:#FED7AA; }
.status-ready{ background:#DCFCE7; color:#166534; border-color:#BBF7D0; }

/* ============ BUTTON ============ */
[data-testid="stButton"] button{
    background:linear-gradient(135deg,#6366F1,#4F46E5) !important;
    color:#fff !important;
    border:none !important;
    border-radius:12px !important;
    box-shadow:0 8px 20px rgba(79,70,229,.28) !important;
    font-weight:700;
    text-transform:none;
    letter-spacing:normal;
    padding:.72rem 1.1rem !important;
    transition:transform .15s ease, box-shadow .15s ease, filter .15s ease;
}
[data-testid="stButton"] button:hover{
    transform:translateY(-2px);
    box-shadow:0 12px 26px rgba(79,70,229,.34) !important;
    filter:brightness(1.05);
}
[data-testid="stButton"] button:active{ transform:translateY(0); }
[data-testid="stButton"] button:disabled{
    background:#E5E7EB !important;
    color:#9CA3AF !important;
    box-shadow:none !important;
}
.st-key-reset_btn button{
    background:#fff !important;
    color:#4B5563 !important;
    border:1px solid var(--border) !important;
    box-shadow:var(--shadow-sm) !important;
}
.st-key-reset_btn button:hover{
    background:#F5F7FF !important;
    color:var(--primary) !important;
    box-shadow:var(--shadow-sm) !important;
}

/* ============ RESULT CARD ============ */
[data-testid="stVerticalBlock"][class*="st-key-result_"]{
    background:var(--surface) !important;
    border:1px solid var(--border) !important;
    border-radius:18px !important;
    box-shadow:var(--shadow) !important;
    padding:1.25rem 1.35rem !important;
    margin-bottom:1.4rem;
}
.result-top{
    display:flex;
    justify-content:space-between;
    align-items:center;
    gap:.6rem;
    margin-bottom:.55rem;
}
.rank-badge{
    border:none;
    border-radius:999px;
    color:#fff;
    font-weight:700;
    font-size:.7rem;
    padding:.25rem .65rem;
    text-transform:uppercase;
    letter-spacing:.04em;
}
.conf-pill{
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:1.25rem;
    font-weight:800;
    color:#fff;
    border:none;
    border-radius:12px;
    padding:.12rem .7rem;
    line-height:1.2;
}
.result-name{
    font-family:'Plus Jakarta Sans', sans-serif;
    font-size:1.3rem;
    font-weight:800;
    line-height:1.2;
    letter-spacing:-0.01em;
    margin-bottom:.65rem;
    text-transform:none;
    color:var(--ink);
}
.result-meta{ display:flex; flex-wrap:wrap; gap:.5rem; align-items:center; }
.urg{
    border:none;
    border-radius:999px;
    font-weight:600;
    font-size:.72rem;
    padding:.2rem .65rem;
    text-transform:none;
}
.urg-sangat-tinggi{ background:#FFE4E6; color:#BE123C; }
.urg-tinggi{ background:#FFEDD5; color:#C2410C; }
.urg-sedang{ background:#FEF3C7; color:#B45309; }
.urg-rendah{ background:#DCFCE7; color:#15803D; }
.match-tag{
    border:none;
    background:#F3F4F6;
    color:#4B5563;
    border-radius:999px;
    font-size:.72rem;
    font-weight:600;
    padding:.2rem .65rem;
}
.bar{
    border:none;
    background:#EEF0F6;
    height:10px;
    border-radius:999px;
    margin:.9rem 0 .4rem 0;
    overflow:hidden;
}
.bar-fill{ height:100%; border-radius:999px; transition:width .4s ease; }
.bar-caption{ font-size:.78rem; font-weight:500; color:var(--muted); margin-bottom:.3rem; }

.result-summary{
    background:#EEF2FF;
    color:#3730A3;
    border:1px solid #C7D2FE;
    border-radius:14px;
    padding:.85rem 1rem;
    font-weight:600;
    font-size:.9rem;
    margin-bottom:1.4rem;
}
.empty-result{
    background:#FFF1F2;
    color:#9F1239;
    border:1px solid #FECDD3;
    border-radius:14px;
    padding:1rem 1.2rem;
    font-weight:500;
    margin-bottom:1rem;
}

/* ============ TABS ============ */
[data-testid="stTabs"] [data-baseweb="tab-list"]{
    flex-wrap:wrap;
    gap:.25rem;
    background:#EEF0F6 !important;
    padding:4px;
    border-radius:12px !important;
    border-bottom:none !important;
}
[data-testid="stTabs"] button[role="tab"]{
    background:transparent !important;
    border:none !important;
    border-radius:9px !important;
    padding:.4rem .75rem !important;
    font-weight:600;
    font-size:.78rem;
    text-transform:none;
    letter-spacing:normal;
    color:#6B7280 !important;
}
[data-testid="stTabs"] button[role="tab"][aria-selected="true"]{
    background:#fff !important;
    color:var(--primary) !important;
    box-shadow:0 2px 6px rgba(17,24,39,.08);
}
[data-testid="stTabs"] [data-baseweb="tab-highlight"]{ background:transparent !important; }
[data-testid="stTabs"] [data-baseweb="tab-border"]{ display:none !important; }

/* ============ SERVIS ============ */
.servis-box{
    background:#F0FDFA;
    border:1px solid #99F6E4;
    border-left:4px solid #14B8A6;
    border-radius:12px;
    padding:.95rem 1.05rem;
    color:#115E59;
    font-size:.93rem;
    line-height:1.55;
    font-weight:500;
}
.biaya-text{ font-size:.88rem; font-weight:600; color:#475569; margin-top:.7rem; }

/* ============ MISC ============ */
.disclaimer{
    font-size:.8rem;
    color:var(--muted);
    border-top:1px solid var(--border);
    padding-top:1rem;
    margin-top:2rem;
    line-height:1.55;
}
hr{ border:none; border-top:1px solid var(--border); }
</style>
""", unsafe_allow_html=True)

# ======================================================
# SIDEBAR
# ======================================================
with st.sidebar:
    st.markdown("""
<div class="side-brand">
  <div class="side-logo">SISCER</div>
  <div class="side-tag">Sistem Pakar Diagnosis Kerusakan Laptop</div>
</div>
<div class="side-stats">
  <div class="stat"><div class="stat-num">12</div><div class="stat-label">JENIS KERUSAKAN</div></div>
  <div class="stat"><div class="stat-num">49</div><div class="stat-label">GEJALA</div></div>
</div>
<div class="side-block">
  <div class="side-h">Cara Pakai</div>
  <ol class="side-list">
    <li>Centang gejala yang dialami.</li>
    <li>Pilih minimal 2 gejala.</li>
    <li>Klik <b>Jalankan Diagnosis</b>.</li>
    <li>Baca hasil &amp; rekomendasi servis.</li>
  </ol>
</div>
<div class="side-block">
  <div class="side-h">Metode</div>
  <div style="font-size:0.82rem;line-height:1.5;">
    <b>Forward Chaining</b> — penalaran maju dari gejala menuju kesimpulan kerusakan.
  </div>
</div>
<div class="side-note">
  Hasil bersifat referensi. Pemeriksaan teknisi tetap dianjurkan untuk diagnosis final.
</div>
""", unsafe_allow_html=True)

# ======================================================
# HERO HEADER
# ======================================================
st.markdown("""
<div class="hero">
  <div class="hero-kicker">Sistem Pakar · Forward Chaining</div>
  <div class="hero-title">DIAGNOSIS<br><span class="hl">KERUSAKAN</span> LAPTOP</div>
  <div class="hero-sub">Deteksi kemungkinan kerusakan laptop dari gejala yang kamu alami, lengkap dengan tingkat keyakinan dan rekomendasi servis.</div>
</div>
<div class="steps">
  <div class="step step-active"><span class="num">01</span> Pilih Gejala</div>
  <span class="step-arrow">→</span>
  <div class="step"><span class="num">02</span> Jalankan</div>
  <span class="step-arrow">→</span>
  <div class="step"><span class="num">03</span> Hasil</div>
</div>
""", unsafe_allow_html=True)

# ======================================================
# INPUT GEJALA
# ======================================================
st.markdown('<div class="section-title"><span class="tag">01</span> Pilih Gejala</div>', unsafe_allow_html=True)

kategori_gejala = get_gejala_by_kategori()

def nama_kategori_bersih(nama: str) -> str:
    # buang emoji / simbol non-teks dari nama kategori
    return re.sub(r"[^\w\s&/()-]", "", nama).strip()

gejala_terpilih = []
kategori_list = list(kategori_gejala.items())
col_a, col_b = st.columns(2)

# epoch dinaikkan saat Reset -> semua checkbox dapat key baru & di-mount ulang (unchecked)
reset_epoch = st.session_state.get("reset_epoch", 0)

def toggle_kategori(open_key):
    st.session_state[open_key] = not st.session_state.get(open_key, False)


for i, (nama_kat, gejala_dict) in enumerate(kategori_list):
    nama_tampil = nama_kategori_bersih(nama_kat)
    # label tombol harus stabil; jumlah terpilih ditampilkan di dalam body
    sudah = sum(1 for k in gejala_dict if st.session_state.get(f"{k}_{reset_epoch}", False))
    open_key = f"open_cat_{i}"
    is_open = st.session_state.get(open_key, False)
    with (col_a if i % 2 == 0 else col_b):
        with st.container(border=True, key=f"cat_card_{i}"):
            st.button(
                f"{'▾' if is_open else '▸'}  {nama_tampil}",
                key=f"cat_toggle_{i}",
                use_container_width=True,
                on_click=toggle_kategori,
                args=(open_key,),
            )
            if is_open:
                if sudah:
                    st.markdown(f'<div class="cat-count">{sudah} gejala dipilih</div>', unsafe_allow_html=True)
                for kode, deskripsi in gejala_dict.items():
                    if st.checkbox(deskripsi, key=f"{kode}_{reset_epoch}"):
                        gejala_terpilih.append(kode)

# ======================================================
# STATUS + AKSI
# ======================================================
n = len(gejala_terpilih)
col_status, col_btn = st.columns([3, 1.4])

with col_status:
    if n == 0:
        st.markdown('<div class="status-strip status-empty">Belum ada gejala dipilih — centang minimal 2 gejala.</div>', unsafe_allow_html=True)
    elif n == 1:
        st.markdown('<div class="status-strip status-one">Baru 1 gejala — tambah 1 lagi agar bisa didiagnosis.</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="status-strip status-ready">{n} gejala dipilih — siap didiagnosis.</div>', unsafe_allow_html=True)

semua_kode_gejala = [k for kat in kategori_gejala.values() for k in kat]


def reset_pilihan():
    # dijalankan sebagai callback: naikkan epoch agar checkbox lama ditinggalkan
    lama = st.session_state.get("reset_epoch", 0)
    st.session_state["reset_epoch"] = lama + 1
    for kode in semua_kode_gejala:
        st.session_state.pop(f"{kode}_{lama}", None)


with col_btn:
    tombol = st.button("Jalankan Diagnosis →", type="primary", use_container_width=True, disabled=(n < 2))
    if n > 0:
        st.button("Reset", key="reset_btn", use_container_width=True, on_click=reset_pilihan)

# ======================================================
# HASIL
# ======================================================
RANK_COLORS = ["#4F46E5", "#0F766E", "#B45309", "#7C3AED", "#BE185D", "#0369A1"]

if tombol:
    st.markdown('<div class="section-title"><span class="tag">03</span> Hasil Diagnosis</div>', unsafe_allow_html=True)

    with st.spinner("Menganalisis gejala..."):
        hasil = diagnosa(gejala_terpilih)

    if not hasil:
        st.markdown("""
<div class="empty-result">
  Tidak ada kerusakan yang teridentifikasi dari kombinasi gejala ini.
  Coba pilih gejala yang lebih spesifik, atau bawa laptop ke teknisi untuk pemeriksaan langsung.
</div>
""", unsafe_allow_html=True)
    else:
        st.markdown(
            f'<div class="result-summary">Ditemukan {len(hasil)} kemungkinan kerusakan '
            f'dari {n} gejala — diurutkan dari tingkat keyakinan tertinggi.</div>',
            unsafe_allow_html=True,
        )

        for i, item in enumerate(hasil):
            color = RANK_COLORS[i % len(RANK_COLORS)]
            conf = item["confidence"]
            urgensi = item["tingkat_urgensi"]
            urgensi_key = urgensi.lower().replace(" ", "-")
            matched = len(item["gejala_matched"]["required"]) + len(item["gejala_matched"]["pendukung"])

            with st.container(border=True, key=f"result_{i}"):
                st.markdown(f"""
<div class="result-top">
  <span class="rank-badge" style="background:{color}">Kemungkinan #{i+1}</span>
  <span class="conf-pill" style="background:{color}">{conf}%</span>
</div>
<div class="result-name">{item['nama']}</div>
<div class="result-meta">
  <span class="urg urg-{urgensi_key}">Urgensi: {urgensi}</span>
  <span class="match-tag">{matched} gejala cocok</span>
</div>
<div class="bar"><div class="bar-fill" style="width:{conf}%;background:{color}"></div></div>
<div class="bar-caption">Tingkat keyakinan {conf}%</div>
""", unsafe_allow_html=True)

                tab_desc, tab_solusi, tab_servis, tab_gejala = st.tabs([
                    "Deskripsi & Penyebab",
                    "Langkah Penanganan",
                    "Rekomendasi Servis",
                    "Gejala yang Cocok",
                ])

                with tab_desc:
                    st.markdown(item["deskripsi"])
                    st.markdown("**Kemungkinan penyebab:**")
                    for p in item["penyebab"]:
                        st.markdown(f"- {p}")

                with tab_solusi:
                    for idx, s in enumerate(item["solusi"], 1):
                        st.markdown(f"**{idx}.** {s}")

                with tab_servis:
                    st.markdown(f"""
<div class="servis-box">{item['rekomendasi_servis']}</div>
<div class="biaya-text">Estimasi biaya: <strong>{item['estimasi_biaya']}</strong></div>
""", unsafe_allow_html=True)

                with tab_gejala:
                    st.markdown("**Gejala utama yang cocok:**")
                    for g in item["gejala_matched"]["required"]:
                        st.markdown(f"- {g}")
                    if item["gejala_matched"]["pendukung"]:
                        st.markdown("**Gejala pendukung yang cocok:**")
                        for g in item["gejala_matched"]["pendukung"]:
                            st.markdown(f"- {g}")

        st.markdown("""
<div class="disclaimer">
Hasil di atas dihasilkan oleh sistem pakar berbasis <em>forward chaining</em> menggunakan basis pengetahuan yang telah disusun.
Hasil ini bersifat referensi dan tidak menggantikan pemeriksaan langsung oleh teknisi profesional.
</div>
""", unsafe_allow_html=True)
