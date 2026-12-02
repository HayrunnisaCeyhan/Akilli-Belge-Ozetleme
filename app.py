import streamlit as st
import os
from dotenv import load_dotenv
from utils import read_document, analyze_with_gemini

st.set_page_config(
    page_title="Akıllı Belge Özetleme",
    page_icon="📄",
    layout="wide",
)

load_dotenv("secret.env")
api_key = os.getenv("GEMINI_API_KEY")

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }
        .step-card {
            background-color: #F7FAF6;
            border: 1px solid #DCE6D8;
            border-radius: 12px;
            padding: 1.15rem 1.3rem;
            margin-bottom: 1rem;
        }
        .step-title {
            font-size: 1.05rem;
            font-weight: 600;
            color: #1E261E;
            margin-bottom: 0.6rem;
        }
        div.stButton > button[kind="primary"] {
            background-color: #7A9436;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.55rem 1rem;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #677E2C;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Akıllı Belge Özetleme ")
st.caption("PDF veya TXT dosyalarınızı yükleyin, saniyeler içinde Gemini sizin için özetlesin.")

col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown('<div class="step-card"><div class="step-title">1. Dosya Yükle</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "PDF veya TXT dosyası seçin",
        type=["pdf", "txt"],
        help="Desteklenen dosya formatları: .pdf ve .txt. Lütfen yalnızca bu formatlarda dosya yükleyin.",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="step-card"><div class="step-title">2. Özetleme Stilini Seç</div>', unsafe_allow_html=True)
    summary_mode = st.radio(
        "Özetleme yöntemini seçin",
        options=["Kısa & Öz", "Maddeler Halinde", "Detaylı Özet"],
        index=0,
        horizontal=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    start_button = st.button("Özeti Oluştur", type="primary", use_container_width=True)

with col2:
    st.markdown('<div class="step-card"><div class="step-title">3. Özet Sonucu</div>', unsafe_allow_html=True)

    if not start_button:
        st.info("Sol taraftan bir dosya yükleyip **Özeti Oluştur** butonuna basın.")

    if start_button:
        if not uploaded_file:
            st.warning("Lütfen bir dosya yükleyin.")
        else:
            with st.spinner(f"{summary_mode} modunda özet hazırlanıyor..."):
                try:
                    raw_text = read_document(uploaded_file)

                    if not raw_text:
                        st.warning("Dosya boş veya okunamıyor. Lütfen geçerli bir dosya yükleyin.")

                    else:
                        result = analyze_with_gemini(text=raw_text, api_key=api_key, summary_style=summary_mode)
                        st.success("Özet başarıyla oluşturuldu!")
                        st.markdown(result)
                        st.download_button("Özeti İndir ", data=result, file_name="ozet.pdf", mime="text/plain", use_container_width=True)

                except Exception as e:
                    st.error(f"Özetleme sırasında bir hata oluştu: {str(e)}")

    st.markdown("</div>", unsafe_allow_html=True)