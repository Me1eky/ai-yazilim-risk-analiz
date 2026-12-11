
import plotly.graph_objects as go


def risk_matrisi_olustur(riskler):

    # Olasılık ve etki değerleri
    olasiliklar = [1, 2, 3, 4, 5]
    etkiler = [1, 2, 3, 4, 5]

    puanlar = []
    hucre_yazilari = []
    detaylar = []

    # Matrisin 25 hücresini oluştur
    for olasilik in olasiliklar:

        puan_satiri = []
        yazi_satiri = []
        detay_satiri = []

        for etki in etkiler:

            # Risk puanını hesapla
            puan = olasilik * etki

            # Bu hücreye ait riskleri bul
            hucre_riskleri = [
                risk["risk_adi"]
                for risk in riskler
                if risk["olasilik"] == olasilik
                and risk["etki"] == etki
            ]

            risk_sayisi = len(hucre_riskleri)

            # Risk seviyesini belirle
            if puan >= 15:
                seviye = "Yüksek"
            elif puan >= 8:
                seviye = "Orta"
            else:
                seviye = "Düşük"

            puan_satiri.append(puan)

            # Hücrede puanı ve risk sayısını göster
            yazi_satiri.append(
                f"<b>{puan}</b><br>{risk_sayisi} risk"
            )

            # Fareyle üzerine gelindiğinde gösterilecek bilgi
            risk_isimleri = (
                "<br>".join(hucre_riskleri)
                if hucre_riskleri
                else "Bu hücrede risk bulunmuyor."
            )

            detay_satiri.append(
                f"Olasılık: {olasilik}<br>"
                f"Etki: {etki}<br>"
                f"Risk puanı: {puan}<br>"
                f"Risk seviyesi: {seviye}<br><br>"
                f"{risk_isimleri}"
            )

        puanlar.append(puan_satiri)
        hucre_yazilari.append(yazi_satiri)
        detaylar.append(detay_satiri)

    # Risk seviyelerine göre renkler
    renkler = [
        [0.0, "#22C55E"],
        [7 / 24, "#22C55E"],
        [7 / 24, "#F59E0B"],
        [14 / 24, "#F59E0B"],
        [14 / 24, "#EF4444"],
        [1.0, "#EF4444"]
    ]

    # Isı haritasını oluştur
    fig = go.Figure(
        data=go.Heatmap(
            z=puanlar,
            x=etkiler,
            y=olasiliklar,
            text=hucre_yazilari,
            customdata=detaylar,
            texttemplate="%{text}",
            textfont=dict(
                size=16,
                color="white"
            ),
            hovertemplate="%{customdata}<extra></extra>",
            colorscale=renkler,
            zmin=1,
            zmax=25,
            showscale=False,
            xgap=4,
            ygap=4
        )
    )

    # Grafik görünümünü düzenle
    fig.update_layout(
        xaxis_title="Etki",
        yaxis_title="Olasılık",
        height=480,
        margin=dict(
            l=40,
            r=40,
            t=20,
            b=40
        )
    )

    fig.update_xaxes(
        tickmode="array",
        tickvals=etkiler,
        side="bottom",
        fixedrange=True
    )

    fig.update_yaxes(
        tickmode="array",
        tickvals=olasiliklar,
        fixedrange=True
    )

    return fig
