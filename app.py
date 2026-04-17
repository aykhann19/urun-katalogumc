import streamlit as st

# 1. SAYFA YAPILANDIRMASI (Geniş ekran, sekme başlığı ve ikon)
st.set_page_config(page_title="Premium Ürün Kataloğum", page_icon="💎", layout="wide")

# Verilerin geçici olarak saklanması
if 'urunler' not in st.session_state:
    st.session_state.urunler = []

# ==========================================
# SOL YAN MENÜ (SIDEBAR) - ÜRÜN EKLEME ALANI
# ==========================================
with st.sidebar:
    st.header("✨ Yeni Ürün Ekle")
    st.write("Kataloğunuza yeni parçalar ekleyin.")
    
    with st.form("urun_formu", clear_on_submit=True):
        isim = st.text_input("📦 Ürün Adı")
        fiyat = st.number_input("💰 Fiyat (TL)", min_value=0.0, step=1.0)
        foto = st.file_uploader("📷 Fotoğraf", type=["jpg", "jpeg", "png"])
        
        # Butonu genişletmek için use_container_width eklendi
        ekle_butonu = st.form_submit_button("Kataloğa Ekle", use_container_width=True)

        if ekle_butonu:
            if isim:
                st.session_state.urunler.append({
                    "ad": isim, 
                    "fiyat": fiyat,
                    "foto": foto
                })
                # Ekranı kaplamayan şık bir bildirim mesajı
                st.toast(f"Tebrikler! {isim} başarıyla eklendi. 🎉")
            else:
                st.error("Lütfen en azından bir ürün adı girin.")

# ==========================================
# ANA EKRAN - VİTRİN VE İSTATİSTİKLER
# ==========================================
st.title("🛍️ Ürün Kataloğum")
st.markdown("Modern ve şık ürün yönetim panelinize hoş geldiniz.")

# Eğer ürün varsa, en üstte Dashboard metriklerini göster
if st.session_state.urunler:
    toplam_urun = len(st.session_state.urunler)
    toplam_deger = sum(urun['fiyat'] for urun in st.session_state.urunler)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Toplam Ürün", f"{toplam_urun} Adet")
    col2.metric("Katalog Değeri", f"{toplam_deger:,.2f} TL")
    col3.metric("Sistem Durumu", "Aktif 🟢")
    
    st.divider() # Araya ince, şık bir çizgi çeker

# ÜRÜN GALERİSİ (Izgara Sistemi)
st.subheader("Ürün Vitrini")

if st.session_state.urunler:
    # Sayfayı yan yana 4 sütuna bölüyoruz
    sutun_sayisi = 4
    sutunlar = st.columns(sutun_sayisi)
    
    for index, urun in enumerate(st.session_state.urunler):
        # Ürünleri sırayla 1., 2., 3., 4. sütunlara yerleştir
        aktif_sutun = sutunlar[index % sutun_sayisi]
        
        # Container border=True ile her ürüne özel çerçeveli bir "Kart" görünümü veriyoruz
        with aktif_sutun.container(border=True):
            if urun["foto"] is not None:
                st.image(urun["foto"], use_container_width=True)
            else:
                # Fotoğraf yoksa boş kalmaması için şık bir kutu
                st.info("📷 Görsel Yok", icon="ℹ️")
                
            st.write(f"**{urun['ad']}**")
            # Fiyatı daha büyük ve renkli yapmak için özel HTML kullandık
            st.markdown(f"<h3 style='color: #2e86c1; margin-top: -15px;'>{urun['fiyat']:,.2f} TL</h3>", unsafe_allow_html=True)
else:
    st.info("Kataloğunuz şu an boş. Sol taraftaki menüden ürün eklemeye başlayabilirsiniz.", icon="🛒")