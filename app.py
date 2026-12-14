import streamlit as st
import streamlit.components.v1 as components
import base64
import mimetypes
import os
import re

# -----------------------------------------------------------------------------
# Sayfa Konfigürasyonu
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="HEDİYEYİ KAP HEDEFİX",
    page_icon="🏆",
    layout="wide"
)

# -----------------------------------------------------------------------------
# Tam Ekran ve Header/Footer Gizleme CSS
# -----------------------------------------------------------------------------
st.markdown("""
    <style>
        /* Streamlit Header ve Footer'ı tamamen gizle */
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}

        /* Ana sayfanın kaydırma çubuğunu gizle */
        body {
            overflow: hidden;
            margin: 0;
            padding: 0;
        }
        
        /* Streamlit'in iç konteyner boşluklarını sıfırla */
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }

        /* iframe'i ekranın tamamına sabitle */
        iframe {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            border: none;
            z-index: 999999;
        }
    </style>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# HTML Dosyasını Okuma ve Gösterme
# -----------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
html_file_path = os.path.join(BASE_DIR, 'index.html')


def gorselleri_gom(html):
    """assets/web/... yollarını base64'e çevirir.

    Streamlit sayfayı bir iframe içinde gösterdiği için göreli dosya yolları
    orada çalışmaz; görseller bu yüzden sayfanın içine gömülür.
    """
    def cevir(eslesme):
        yol = eslesme.group(0)
        tur = mimetypes.guess_type(yol)[0] or 'image/webp'
        with open(os.path.join(BASE_DIR, yol), 'rb') as dosya:
            veri = base64.b64encode(dosya.read()).decode('ascii')
        return f'data:{tur};base64,{veri}'

    return re.sub(r'assets/web/[\w-]+\.(?:webp|jpg|png)', cevir, html)


if os.path.exists(html_file_path):
    try:
        with open(html_file_path, 'r', encoding='utf-8') as f:
            html_code = gorselleri_gom(f.read())

        # scrolling=True şart: küçük telefonlarda oyun ekranı görünümden uzun,
        # kapalı olursa 3. kutuya ulaşılamıyor.
        components.html(html_code, height=2000, scrolling=True)  # Yüksekliği CSS ezer.

    except Exception as e:
        st.error(f"Hata: {e}")
else:
    st.error("index.html bulunamadı! Lütfen dosyanın app.py ile aynı klasörde olduğundan emin olun.")
