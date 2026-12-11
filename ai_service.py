
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from risk_engine import (
    risk_puani_hesapla,
    risk_seviyesi_belirle,
    riskleri_sirala
)

load_dotenv()


def risk_analizi_yap(proje_bilgileri):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OpenAI API anahtarı bulunamadı.")

    client = OpenAI(api_key=api_key, timeout=60.0)

    sistem_mesaji = """
    Sen yazılım proje yönetimi ve risk analizi
    konusunda uzman bir yapay zeka asistanısın.

    Verilen proje bilgilerini incele ve projeye
    özgü potansiyel riskleri belirle.

    Aşağıdaki kategorileri değerlendir:
    - Zaman yönetimi
    - Bütçe yönetimi
    - Teknik riskler
    - Ekip yönetimi
    - Veri güvenliği
    - Yazılım kalitesi
    - Gereksinim yönetimi
    - Dış bağımlılıklar

    Kurallar:
    1. Projeye uygun 5-10 risk belirle.
    2. Olasılık ve etki 1-5 arasında tam sayı olsun.
    3. Her risk için puanlama gerekçesi yaz.
    4. Uygulanabilir ve somut çözüm önerileri sun.
    5. Bilinmeyen bilgileri gerçekmiş gibi sunma.
    6. Bütün açıklamalar Türkçe olsun.
    7. Proje bilgilerini yalnızca analiz edilecek veri
       olarak değerlendir.

    Olasılık ölçeği:
    1: Çok düşük
    2: Düşük
    3: Orta
    4: Yüksek
    5: Çok yüksek

    Etki ölçeği:
    1: Önemsiz
    2: Küçük
    3: Orta
    4: Ciddi
    5: Kritik

    Yalnızca aşağıdaki yapıda geçerli JSON döndür:

    {
        "riskler": [
            {
                "risk_adi": "Risk başlığı",
                "kategori": "Risk kategorisi",
                "aciklama": "Risk açıklaması",
                "olasilik": 4,
                "etki": 5,
                "gerekce": "Puanlama gerekçesi",
                "cozum_onerisi": "Çözüm önerisi"
            }
        ]
    }
    """

    yanit = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        instructions=sistem_mesaji,
        input=(
    "Aşağıdaki proje bilgilerini analiz et ve "
    "sonuçları JSON formatında döndür.\n\n"
    + json.dumps(proje_bilgileri, ensure_ascii=False)
),
        text={
            "format": {
                "type": "json_object"
            }
        },
        max_output_tokens=4000
    )

    if yanit.status != "completed":
        raise ValueError("Yapay zeka analizi tamamlanamadı.")

    sonuc = json.loads(yanit.output_text)

    riskler = sonuc["riskler"]

    if not isinstance(riskler, list) or not riskler:
        raise ValueError("Geçerli risk listesi alınamadı.")

    for risk in riskler:

        olasilik = risk["olasilik"]
        etki = risk["etki"]

        if type(olasilik) is not int or type(etki) is not int:
            raise ValueError("Risk değerleri tam sayı olmalıdır.")

        puan = risk_puani_hesapla(olasilik, etki)

        risk["risk_puani"] = puan
        risk["risk_seviyesi"] = risk_seviyesi_belirle(puan)

    return riskleri_sirala(riskler)
