
def risk_puani_hesapla(olasilik, etki):
    """Olasılık ve etki değerlerinden risk puanı hesaplar."""

    if not 1 <= olasilik <= 5:
        raise ValueError("Olasılık 1 ile 5 arasında olmalıdır.")

    if not 1 <= etki <= 5:
        raise ValueError("Etki 1 ile 5 arasında olmalıdır.")

    return olasilik * etki


def risk_seviyesi_belirle(puan):
    """Risk puanına göre risk seviyesini belirler."""

    if not 1 <= puan <= 25:
        raise ValueError("Risk puanı 1 ile 25 arasında olmalıdır.")

    if puan >= 15:
        return "Yüksek"
    elif puan >= 8:
        return "Orta"
    else:
        return "Düşük"


def risk_rengi_belirle(puan):
    """Risk seviyesine uygun renk döndürür."""

    seviye = risk_seviyesi_belirle(puan)

    renkler = {
        "Yüksek": "#EF4444",
        "Orta": "#F59E0B",
        "Düşük": "#22C55E"
    }

    return renkler[seviye]


def genel_risk_skoru(riskler):
    """Risk puanlarının ortalamasını 100 üzerinden hesaplar."""

    if not riskler:
        return 0

    toplam = sum(
        risk_puani_hesapla(r["olasilik"], r["etki"])
        for r in riskler
    )

    return round(toplam / (len(riskler) * 25) * 100, 2)


def riskleri_sirala(riskler):
    """Riskleri en yüksek puandan en düşüğe sıralar."""

    return sorted(
        riskler,
        key=lambda r: risk_puani_hesapla(
            r["olasilik"], r["etki"]
        ),
        reverse=True
    )

