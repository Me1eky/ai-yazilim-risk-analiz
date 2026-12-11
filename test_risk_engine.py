
import pytest

from risk_engine import (
    risk_puani_hesapla,
    risk_seviyesi_belirle,
    genel_risk_skoru,
    riskleri_sirala
)


# Risk puanı hesaplama testleri
def test_dusuk_risk_puani():
    assert risk_puani_hesapla(1, 2) == 2


def test_orta_risk_puani():
    assert risk_puani_hesapla(3, 4) == 12


def test_yuksek_risk_puani():
    assert risk_puani_hesapla(5, 5) == 25


# Risk seviyesi testleri
@pytest.mark.parametrize("puan, beklenen", [
    (1, "Düşük"),
    (7, "Düşük"),
    (8, "Orta"),
    (14, "Orta"),
    (15, "Yüksek"),
    (25, "Yüksek")
])
def test_risk_seviyeleri(puan, beklenen):
    assert risk_seviyesi_belirle(puan) == beklenen


# Geçersiz değer testleri
@pytest.mark.parametrize("olasilik, etki", [
    (0, 3),
    (6, 3),
    (3, 0),
    (3, 6),
    (-1, 4)
])
def test_gecersiz_degerler(olasilik, etki):
    with pytest.raises(ValueError):
        risk_puani_hesapla(olasilik, etki)


@pytest.mark.parametrize("puan", [0, 26])
def test_gecersiz_risk_puani(puan):
    with pytest.raises(ValueError):
        risk_seviyesi_belirle(puan)


# Genel risk skoru testi
def test_genel_risk_skoru():
    riskler = [
        {"olasilik": 5, "etki": 5},
        {"olasilik": 3, "etki": 5}
    ]

    assert genel_risk_skoru(riskler) == 80.0


# Boş risk listesi testi
def test_bos_risk_listesi():
    assert genel_risk_skoru([]) == 0


# Risklerin önceliğe göre sıralanması
def test_risk_siralama():
    riskler = [
        {"olasilik": 1, "etki": 2},
        {"olasilik": 5, "etki": 5},
        {"olasilik": 3, "etki": 4}
    ]

    sonuc = riskleri_sirala(riskler)

    puanlar = [
        risk_puani_hesapla(
            r["olasilik"], r["etki"]
        )
        for r in sonuc
    ]

    assert puanlar == [25, 12, 2]
