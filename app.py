
import streamlit as st
import pandas as pd
import plotly.express as px

from ai_service import risk_analizi_yap
from risk_engine import genel_risk_skoru
from risk_matrix import risk_matrisi_olustur
from database import (
    veritabani_olustur,
    analiz_kaydet,
    analizleri_getir,
    analiz_getir,
    analiz_sil,
    istatistikleri_getir
)
from pdf_service import pdf_raporu_olustur

# Sayfa ayarları
st.set_page_config(
    page_title="AI Risk Analiz Sistemi",
    page_icon="🛡️",
    layout="wide"
)

veritabani_olustur()

# Sol menü
with st.sidebar:
    st.title("RiskAI")
    st.caption("Akıllı Yazılım Risk Yönetimi")

    sayfa = st.radio(
        "Menü",
        [
            "Ana Sayfa",
            "Yeni Proje Analizi",
            "Geçmiş Analizler",
            "Raporlar"
        ]
    )

    st.divider()
    st.caption("AI Destekli Yazılım Risk Analiz Sistemi")
    st.caption("Versiyon 1.0.0")


# Ana sayfa
if sayfa == "Ana Sayfa":

    st.title("AI Destekli Yazılım Risk Analiz Sistemi")

    st.write(
        "Yazılım projelerinizdeki potansiyel riskleri "
        "belirleyin, değerlendirin ve çözüm önerileri alın."
    )

    st.divider()

    
    istatistikler = istatistikleri_getir()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Toplam Proje",
        istatistikler["toplam_proje"]
    )

    col2.metric(
        "Tespit Edilen Risk",
        istatistikler["toplam_risk"]
    )

    col3.metric(
        "Yüksek Risk",
        istatistikler["yuksek_risk"]
    )

    col4.metric(
        "Tamamlanan Analiz",
        istatistikler["tamamlanan_analiz"]
    )

    st.divider()

    st.subheader("Sistem Nasıl Çalışır?")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info(
            "**1. Proje Bilgileri**\n\n"
            "Projenizin kapsamını, süresini, "
            "bütçesini ve ekip bilgilerini girin."
        )

    with c2:
        st.info(
            "**2. Yapay Zekâ Analizi**\n\n"
            "Yapay zekâ potansiyel riskleri "
            "belirler ve değerlendirir."
        )

    with c3:
        st.info(
            "**3. Risk Raporu**\n\n"
            "Risk puanlarını ve çözüm "
            "önerilerini inceleyin."
        )


# Yeni proje analizi
elif sayfa == "Yeni Proje Analizi":

    st.title("Yeni Proje Analizi")

    with st.form("proje_formu"):

        proje_adi = st.text_input("Proje Adı")

        proje_turu = st.multiselect(
            "Proje Türü (Birden fazla seçebilirsiniz)",
            [
                "Web Uygulaması",
                "Mobil Uygulama",
                "Masaüstü Uygulaması",
                "Yapay Zekâ Projesi",
                "IoT Projesi",
                "Diğer"
            ]
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            ekip = st.number_input(
                "Ekip Büyüklüğü",
                min_value=1,
                value=3
            )

        with col2:
            sure = st.number_input(
                "Proje Süresi (Hafta)",
                min_value=1,
                value=8
            )

        with col3:
            butce = st.number_input(
                "Proje Bütçesi (TL)",
                min_value=0,
                step=1000
            )

        teknolojiler = st.text_input(
            "Kullanılacak Teknolojiler",
            placeholder="Python, Flutter, Firebase..."
        )

        aciklama = st.text_area(
            "Proje Açıklaması",
            height=150
        )

        kisitlar = st.text_area(
            "Proje Kısıtları ve Bilinen Sorunlar",
            placeholder="Zaman kısıtı, deneyim eksikliği..."
        )

        analiz_et = st.form_submit_button(
            "Risk Analizini Başlat",
            use_container_width=True
        )

    
    if analiz_et:

        if not proje_adi.strip() or not aciklama.strip():
            st.warning(
                "Lütfen proje adını ve açıklamasını giriniz."
            )

        else:

            proje_bilgileri = {
                "proje_adi": proje_adi,
                "proje_turu": proje_turu,
                "ekip_buyuklugu": ekip,
                "sure_hafta": sure,
                "butce_tl": butce,
                "teknolojiler": teknolojiler,
                "aciklama": aciklama,
                "kisitlar": kisitlar
            }

            try:
                with st.spinner(
                    "Yapay zekâ projenizi analiz ediyor..."
                ):
                    riskler = risk_analizi_yap(
                        proje_bilgileri
                    )

                st.session_state["riskler"] = riskler
                st.session_state["proje_bilgileri"] = (
                    proje_bilgileri
                )
                
                analiz_id = analiz_kaydet(
                    proje_bilgileri,
                    riskler
                )

                st.session_state["analiz_id"] = analiz_id

                st.success(
                    "Risk analizi başarıyla tamamlandı."
                )

            except Exception as hata:
                st.error(f"Analiz başarısız: {hata}")

    if "riskler" in st.session_state:

        riskler = st.session_state["riskler"]

        st.divider()
        st.header("Risk Analiz Sonuçları")

        st.subheader(
            st.session_state["proje_bilgileri"]["proje_adi"]
        )

        genel_skor = genel_risk_skoru(riskler)

        yuksek = sum(
            r["risk_seviyesi"] == "Yüksek"
            for r in riskler
        )

        orta = sum(
            r["risk_seviyesi"] == "Orta"
            for r in riskler
        )

        dusuk = sum(
            r["risk_seviyesi"] == "Düşük"
            for r in riskler
        )

        c1, c2, c3, c4, c5 = st.columns(5)

        c1.metric("Genel Risk Skoru", f"{genel_skor}/100")
        c2.metric("Toplam Risk", len(riskler))
        c3.metric("Yüksek Risk", yuksek)
        c4.metric("Orta Risk", orta)
        c5.metric("Düşük Risk", dusuk)

        st.divider()

        df = pd.DataFrame(riskler)

        grafik1, grafik2 = st.columns(2)

        renkler = {
            "Yüksek": "#EF4444",
            "Orta": "#F59E0B",
            "Düşük": "#22C55E"
        }

        with grafik1:

            st.subheader("Risk Puanları")

            fig = px.bar(
                df,
                x="risk_puani",
                y="risk_adi",
                color="risk_seviyesi",
                orientation="h",
                color_discrete_map=renkler,
                labels={
                    "risk_puani": "Risk Puanı",
                    "risk_adi": "Risk",
                    "risk_seviyesi": "Seviye"
                }
            )

            fig.update_yaxes(autorange="reversed")
            fig.update_xaxes(range=[0, 25])

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with grafik2:

            st.subheader("Risk Seviyesi Dağılımı")

            fig2 = px.pie(
                df,
                names="risk_seviyesi",
                color="risk_seviyesi",
                color_discrete_map=renkler,
                hole=0.45
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )


        st.divider()
        st.subheader("5×5 Risk Matrisi")

        st.write(
            "Risklerin gerçekleşme olasılığı ve "
            "etkisine göre dağılımı."
        )

        matris = risk_matrisi_olustur(riskler)

        st.plotly_chart(
            matris,
            use_container_width=True
        )

        st.markdown(
            "🟢 **Düşük Risk (1–7)**　"
            "🟠 **Orta Risk (8–14)**　"
            "🔴 **Yüksek Risk (15–25)**"
        )

        st.caption(
            "Risk puanı = Olasılık × Etki. "
            "Risk isimlerini görmek için farenizi "
            "matris hücrelerinin üzerine getirin."
        )

        st.divider()
        st.subheader("Risk Listesi")

        tablo = df[[
            "risk_adi",
            "kategori",
            "olasilik",
            "etki",
            "risk_puani",
            "risk_seviyesi"
        ]].rename(columns={
            "risk_adi": "Risk Adı",
            "kategori": "Kategori",
            "olasilik": "Olasılık",
            "etki": "Etki",
            "risk_puani": "Risk Puanı",
            "risk_seviyesi": "Risk Seviyesi"
        })

        st.dataframe(
            tablo,
            use_container_width=True,
            hide_index=True
        )

        st.divider()
        st.subheader("Detaylı Riskler ve Çözüm Önerileri")

        for risk in riskler:

            simge = {
                "Yüksek": "🔴",
                "Orta": "🟠",
                "Düşük": "🟢"
            }[risk["risk_seviyesi"]]

            with st.expander(
                f"{simge} {risk['risk_adi']} "
                f"— {risk['risk_puani']}/25"
            ):

                st.write(
                    "**Kategori:**", risk["kategori"]
                )

                st.write(
                    "**Açıklama:**", risk["aciklama"]
                )

                st.write(
                    "**Olasılık:**", risk["olasilik"]
                )

                st.write(
                    "**Etki:**", risk["etki"]
                )

                st.write(
                    "**Puanlama gerekçesi:**",
                    risk["gerekce"]
                )

                st.success(
                    "Çözüm önerisi: "
                    + risk["cozum_onerisi"]
                )

        st.caption(
            "Risk değerlendirmeleri yapay zekâ "
            "tahminlerine dayanmaktadır."
        )



# Geçmiş analizler

elif sayfa == "Geçmiş Analizler":

    st.title("Geçmiş Analizler")

    st.write(
        "Daha önce gerçekleştirilen risk analizlerini "
        "görüntüleyebilir ve yönetebilirsiniz."
    )

    kayitlar = analizleri_getir()

    if not kayitlar:

        st.info(
            "Henüz kaydedilmiş analiz bulunmuyor."
        )

    else:

        st.metric(
            "Kaydedilen Analiz Sayısı",
            len(kayitlar)
        )

        st.divider()

        
        for kayit in kayitlar:

            with st.container(border=True):

                c1, c2, c3 = st.columns([4, 1, 1])

                with c1:

                    st.subheader(kayit["proje_adi"])

                    st.caption(
                        f"Analiz tarihi: {kayit['tarih']}"
                    )

                    st.write(
                        f"Genel risk skoru: "
                        f"**{kayit['genel_skor']}/100**"
                    )

                with c2:

                    acik_mi = (
                        st.session_state.get("secili_analiz")
                        == kayit["id"]
                    )

                    if st.button(
                        "Kapat" if acik_mi else "Görüntüle",
                        key=f"gor_{kayit['id']}"
                    ):

                        if acik_mi:
                            st.session_state.pop(
                                "secili_analiz", None
                            )
                        else:
                            st.session_state["secili_analiz"] = (
                                kayit["id"]
                            )

                        st.rerun()

                with c3:

                    if st.button(
                        "Sil",
                        key=f"sil_{kayit['id']}"
                    ):

                        st.session_state["silinecek_analiz"] = (
                            kayit["id"]
                        )



        # Silme onayı
        if "silinecek_analiz" in st.session_state:

            sil_id = st.session_state["silinecek_analiz"]

            st.warning(
                "Bu analizi kalıcı olarak silmek "
                "istediğinizden emin misiniz?"
            )

            c1, c2 = st.columns(2)

            with c1:

                if st.button("Evet, sil"):

                    analiz_sil(sil_id)

                    if st.session_state.get(
                        "secili_analiz"
                    ) == sil_id:
                        st.session_state.pop(
                            "secili_analiz", None
                        )

                    st.session_state.pop(
                        "silinecek_analiz", None
                    )

                    st.rerun()

            with c2:

                if st.button("Vazgeç"):

                    st.session_state.pop(
                        "silinecek_analiz", None
                    )

                    st.rerun()

        # Seçilen analizin detayları
        if "secili_analiz" in st.session_state:

            secilen = analiz_getir(
                st.session_state["secili_analiz"]
            )

            if secilen:

                st.divider()

                st.header(secilen["proje_adi"])

                riskler = secilen["riskler"]

                st.metric(
                    "Genel Risk Skoru",
                    f"{secilen['genel_skor']}/100"
                )

                st.subheader("5×5 Risk Matrisi")

                st.plotly_chart(
                    risk_matrisi_olustur(riskler),
                    use_container_width=True
                )

                st.subheader("Risk Listesi")

                df = pd.DataFrame(riskler)

                st.dataframe(
                    df[[
                        "risk_adi",
                        "kategori",
                        "olasilik",
                        "etki",
                        "risk_puani",
                        "risk_seviyesi"
                    ]].rename(columns={
                        "risk_adi": "Risk Adı",
                        "kategori": "Kategori",
                        "olasilik": "Olasılık",
                        "etki": "Etki",
                        "risk_puani": "Risk Puanı",
                        "risk_seviyesi": "Risk Seviyesi"
                    }),
                    hide_index=True,
                    use_container_width=True
                )

                st.subheader("Risk Detayları")

                for risk in riskler:

                    with st.expander(
                        f"{risk['risk_adi']} "
                        f"— {risk['risk_puani']}/25"
                    ):

                        st.write(
                            "**Açıklama:**",
                            risk["aciklama"]
                        )

                        st.write(
                            "**Gerekçe:**",
                            risk["gerekce"]
                        )

                        st.success(
                            risk["cozum_onerisi"]
                        )



#Raporlar
elif sayfa == "Raporlar":

    st.title("Risk Analiz Raporları")

    st.write(
        "Kaydedilen proje analizlerini PDF "
        "raporu olarak indirebilirsiniz."
    )

    kayitlar = analizleri_getir()

    if not kayitlar:

        st.info(
            "Rapor oluşturmak için önce "
            "bir proje analizi yapmalısınız."
        )

    else:

        secenekler = {
            kayit["id"]: (
                f"{kayit['proje_adi']} "
                f"- {kayit['tarih']}"
            )
            for kayit in kayitlar
        }

        secilen_id = st.selectbox(
            "Rapor oluşturulacak projeyi seçin",
            options=list(secenekler.keys()),
            format_func=lambda x: secenekler[x]
        )

        analiz = analiz_getir(secilen_id)

        if analiz:

            st.divider()

            st.subheader(analiz["proje_adi"])

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Genel Risk Skoru",
                f"{analiz['genel_skor']}/100"
            )

            c2.metric(
                "Toplam Risk",
                len(analiz["riskler"])
            )

            c3.metric(
                "Yüksek Risk",
                sum(
                    r["risk_seviyesi"] == "Yüksek"
                    for r in analiz["riskler"]
                )
            )

            st.divider()

            try:

                pdf = pdf_raporu_olustur(analiz)

                st.download_button(
                    label="PDF Raporunu İndir",
                    data=pdf,
                    file_name=(
                        f"risk_analiz_{secilen_id}.pdf"
                    ),
                    mime="application/pdf",
                    width="stretch"
                )

            except Exception as hata:

                st.error(
                    f"PDF oluşturulamadı: {hata}"
                )

