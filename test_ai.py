
import json
from ai_service import risk_analizi_yap

proje = {
    "proje_adi": "E-Ticaret Uygulamasi",
    "proje_turu": "Mobil Uygulama",
    "ekip_buyuklugu": 2,
    "sure_hafta": 4,
    "butce_tl": 10000,
    "teknolojiler": "Flutter, Firebase",
    "aciklama": (
        "Kullanicilarin urun satin alabildigi "
        "ve online odeme yapabildigi uygulama."
    ),
    "kisitlar": (
        "Ekip deneyimsiz ve proje suresi kisitli."
    )
}

riskler = risk_analizi_yap(proje)

print(json.dumps(
    riskler,
    ensure_ascii=False,
    indent=4
))
