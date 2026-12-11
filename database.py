
import sqlite3
import json
from pathlib import Path
from datetime import datetime
from risk_engine import genel_risk_skoru


DB_PATH = Path(__file__).resolve().parent / "risk_analiz.db"


# Veritabanı ve tablo oluşturma
def veritabani_olustur():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS analizler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                proje_adi TEXT NOT NULL,
                proje_bilgileri TEXT NOT NULL,
                riskler TEXT NOT NULL,
                genel_skor REAL NOT NULL,
                tarih TEXT NOT NULL
            )
        """)


# Analiz sonuçlarını kaydetme
def analiz_kaydet(proje_bilgileri, riskler):

    with sqlite3.connect(DB_PATH) as conn:

        cursor = conn.execute("""
            INSERT INTO analizler (
                proje_adi,
                proje_bilgileri,
                riskler,
                genel_skor,
                tarih
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            proje_bilgileri["proje_adi"],
            json.dumps(proje_bilgileri, ensure_ascii=False),
            json.dumps(riskler, ensure_ascii=False),
            genel_risk_skoru(riskler),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        return cursor.lastrowid


# Geçmiş analizleri listeleme
def analizleri_getir():

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        kayitlar = conn.execute("""
            SELECT id, proje_adi, genel_skor, tarih
            FROM analizler
            ORDER BY id DESC
        """).fetchall()

        return [dict(kayit) for kayit in kayitlar]


# Belirli bir analizin detaylarını getirme
def analiz_getir(analiz_id):

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        kayit = conn.execute("""
            SELECT * FROM analizler
            WHERE id = ?
        """, (analiz_id,)).fetchone()

        if kayit is None:
            return None

        sonuc = dict(kayit)

        sonuc["proje_bilgileri"] = json.loads(
            sonuc["proje_bilgileri"]
        )

        sonuc["riskler"] = json.loads(
            sonuc["riskler"]
        )

        return sonuc


# Analiz silme
def analiz_sil(analiz_id):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            DELETE FROM analizler
            WHERE id = ?
        """, (analiz_id,))


# Ana sayfa istatistiklerini hesaplama
def istatistikleri_getir():

    with sqlite3.connect(DB_PATH) as conn:

        kayitlar = conn.execute("""
            SELECT proje_adi, riskler
            FROM analizler
        """).fetchall()

    toplam_proje = len({
        kayit[0].strip().casefold()
        for kayit in kayitlar
    })

    toplam_risk = 0
    yuksek_risk = 0

    for kayit in kayitlar:

        riskler = json.loads(kayit[1])

        toplam_risk += len(riskler)

        yuksek_risk += sum(
            risk["risk_seviyesi"] == "Yüksek"
            for risk in riskler
        )

    return {
        "toplam_proje": toplam_proje,
        "toplam_risk": toplam_risk,
        "yuksek_risk": yuksek_risk,
        "tamamlanan_analiz": len(kayitlar)
    }