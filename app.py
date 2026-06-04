import streamlit as st
from culture_sport_fsm import EduFSM

st.set_page_config(
    page_title="Nusantara Hub - Dark Dashboard",
    page_icon="🇮🇩",
    layout="wide"
)

# =========================================================
# UI BARU: MODERN DARK DASHBOARD (CHARCOAL & NEON TEAL)
# =========================================================
st.markdown("""
<style>
/* Background Utama - Dark Mode Premium */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    color: #f1f5f9 !important;
}

/* Judul Utama */
h1, h2, h3 {
    color: #00f5d4 !important; /* Warna Hijau/Biru Neon */
    font-weight: 700 !important;
}

/* Kotak Bubble Chat */
.stChatMessage {
    background-color: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1) !important;
    margin-bottom: 12px !important;
}

/* Warna Teks di Dalam Chat Bubble */
.stChatMessage p, .stChatMessage li, .stChatMessage h3 {
    color: #f8fafc !important; /* Putih Terang */
}

/* Panel Informasi Kanan */
.info-card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border-top: 4px solid #00f5d4;
    box-shadow: 0 10px 15px -3px rgba(0,0,0,0.3);
    margin-bottom: 15px;
}

.info-card-title {
    color: #00f5d4;
    font-weight: bold;
    font-size: 1rem;
    margin-bottom: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.info-card-item {
    padding: 6px 10px;
    font-size: 0.85rem;
    color: #cbd5e1;
    background: #0f172a;
    margin-bottom: 5px;
    border-radius: 6px;
    display: inline-block;
    margin-right: 5px;
    border-left: 2px solid #38bdf8;
}

/* Styling Komponen Tab */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background-color: #1e293b !important;
    color: #94a3b8 !important;
    border-radius: 6px 6px 0px 0px !important;
    padding: 10px 20px !important;
    border: 1px solid #334155 !important;
}

.stTabs [aria-selected="true"] {
    background-color: #00f5d4 !important;
    color: #0f172a !important;
    font-weight: bold !important;
}

/* ====================================================
   PERBAIKAN UTAMA: STYLING EXPANDER DI TAB KOLEKSI
   ==================================================== */
/* Mengubah background container expander jadi abu-abu gelap kontras */
div[data-testid="stExpander"] {
    background-color: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 10px rgba(0,0,0,0.2) !important;
    margin-bottom: 10px !important;
}

/* Judul Baris Sebelum Dibuka */
div[data-testid="stExpander"] summary {
    color: #38bdf8 !important; /* Warna Biru Cyan */
    font-weight: 600 !important;
    font-size: 1.05rem !important;
}

/* Isi Teks Di Dalam Expander saat dibuka - DIJAMIN KONTRAS */
div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p,
div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] li,
div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] strong {
    color: #f8fafc !important; /* Warna putih terang di atas abu-abu gelap */
    font-weight: 400 !important;
    line-height: 1.6 !important;
}
</style>
""", unsafe_allow_html=True)

if "bot" not in st.session_state:
    st.session_state.bot = EduFSM()
    st.session_state.bot.step()
    st.session_state.history = [
        {
            "role": "assistant",
            "content": st.session_state.bot.get_response()
        }
    ]

st.title("🖥️ Nusantara Hub Dashboard")
st.write("Sistem analisis bahasa alami berbasis **Finite State Machine (FSM)** untuk edukasi kebudayaan & olahraga.")

tab1, tab2 = st.tabs(["💬 Konsol Chatbot", "📊 Database Pengetahuan"])

with tab1:
    col1, col2 = st.columns([2, 1])

    with col2:
        st.markdown("<div class='info-card'><div class='info-card-title'>🎯 Keyword Aktif di Sistem:</div>", unsafe_allow_html=True)
        from nlp_engine import NLPEngine
        engine_data = NLPEngine().knowledge
        for topic in engine_data.keys():
            st.markdown(f"<span class='info-card-item'>{topic.title()}</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("🚨 Reset Logika FSM", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    with col1:
        chat_container = st.container(height=450)

        with chat_container:
            for msg in st.session_state.history:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])

        if prompt := st.chat_input("Ketik di sini (contoh: tolong jelaskan regulasi bola basket)"):
            st.session_state.history.append({"role": "user", "content": prompt})
            st.session_state.bot.step(prompt)
            reply = st.session_state.bot.get_response()
            st.session_state.history.append({"role": "assistant", "content": reply})
            st.rerun()

with tab2:
    st.subheader("📊 Isi Repositori Data Statis")
    st.write("Berikut adalah seluruh rangkuman materi yang tertanam pada database :")
    
    for topic, info in engine_data.items():
        with st.expander(f"{info['emoji']} DATA: {topic.upper()} - {info['desc']}"):
            st.markdown(info['content'])