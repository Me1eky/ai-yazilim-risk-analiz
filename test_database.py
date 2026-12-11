
import pytest
import database


@pytest.fixture
def test_db(tmp_path, monkeypatch):

    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test_risk.db"
    )

    database.veritabani_olustur()


@pytest.fixture
def ornek_veri():

    proje = {
        "proje_adi": "Test Projesi"
    }

    riskler = [
        {
            "risk_adi": "Zaman Riski",
            "olasilik": 4,
            "etki": 5,
            "risk_puani": 20,
            "risk_seviyesi": "Yüksek"
        }
    ]

    return proje, riskler


# Boş veritabanı testi
def test_bos_veritabani(test_db):

    assert database.analizleri_getir() == []


# Analiz kaydetme testi
def test_analiz_kaydet(test_db, ornek_veri):

    proje, riskler = ornek_veri

    analiz_id = database.analiz_kaydet(
        proje, riskler
    )

    assert analiz_id > 0


# Analiz listeleme testi
def test_analiz_listeleme(test_db, ornek_veri):

    proje, riskler = ornek_veri

    database.analiz_kaydet(proje, riskler)

    kayitlar = database.analizleri_getir()

    assert len(kayitlar) == 1
    assert kayitlar[0]["proje_adi"] == "Test Projesi"


# Analiz detaylarını getirme testi
def test_analiz_getir(test_db, ornek_veri):

    proje, riskler = ornek_veri

    analiz_id = database.analiz_kaydet(
        proje, riskler
    )

    sonuc = database.analiz_getir(analiz_id)

    assert sonuc["proje_adi"] == "Test Projesi"
    assert sonuc["genel_skor"] == 80.0
    assert sonuc["riskler"] == riskler


# Analiz silme testi
def test_analiz_sil(test_db, ornek_veri):

    proje, riskler = ornek_veri

    analiz_id = database.analiz_kaydet(
        proje, riskler
    )

    database.analiz_sil(analiz_id)

    assert database.analiz_getir(analiz_id) is None
    assert database.analizleri_getir() == []


# Ana sayfa sayaçları testi
def test_istatistikler(test_db, ornek_veri):

    proje, riskler = ornek_veri

    database.analiz_kaydet(proje, riskler)

    sonuc = database.istatistikleri_getir()

    assert sonuc["toplam_proje"] == 1
    assert sonuc["toplam_risk"] == 1
    assert sonuc["yuksek_risk"] == 1
    assert sonuc["tamamlanan_analiz"] == 1
