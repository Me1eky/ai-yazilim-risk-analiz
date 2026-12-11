
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def pdf_raporu_olustur(analiz):

    # Türkçe karakter desteği
    font_yolu = Path("C:/Windows/Fonts/arial.ttf")
    kalin_font = Path("C:/Windows/Fonts/arialbd.ttf")

    pdfmetrics.registerFont(
        TTFont("Arial", str(font_yolu))
    )

    pdfmetrics.registerFont(
        TTFont("ArialBold", str(kalin_font))
    )

    # PDF dosyasını bellekte oluştur
    buffer = BytesIO()

    belge = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=40,
        bottomMargin=40
    )

    baslik = ParagraphStyle(
        "Baslik",
        fontName="ArialBold",
        fontSize=22,
        leading=28,
        textColor=colors.HexColor("#17324D"),
        spaceAfter=15
    )

    alt_baslik = ParagraphStyle(
        "AltBaslik",
        fontName="ArialBold",
        fontSize=13,
        leading=18,
        textColor=colors.HexColor("#17324D"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal = ParagraphStyle(
        "Normal",
        fontName="Arial",
        fontSize=10,
        leading=15,
        spaceAfter=6
    )

    icerik = []

    proje = analiz["proje_bilgileri"]
    riskler = analiz["riskler"]

    def metin(yazi):
        return Paragraph(escape(str(yazi)), normal)

    def tablo_olustur(veriler, genislikler):

        tablo = Table(
            veriler,
            colWidths=genislikler,
            repeatRows=1
        )

        tablo.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#17324D")),

            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.white),

            ("FONTNAME", (0, 0), (-1, 0),
             "ArialBold"),

            ("FONTNAME", (0, 1), (-1, -1),
             "Arial"),

            ("FONTSIZE", (0, 0), (-1, -1), 9),

            ("GRID", (0, 0), (-1, -1), 0.5,
             colors.HexColor("#D1D5DB")),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white,
              colors.HexColor("#F3F4F6")]),

            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
        ]))

        return tablo

    # Rapor başlığı
    icerik.append(
        Paragraph("RiskAI", baslik)
    )

    icerik.append(
        Paragraph(
            "Yazılım Projesi Risk Analiz Raporu",
            alt_baslik
        )
    )

    icerik.append(
        metin(f"Analiz tarihi: {analiz['tarih']}")
    )

    icerik.append(Spacer(1, 10))

    # 1. Proje bilgileri
    icerik.append(
        Paragraph("1. Proje Bilgileri", alt_baslik)
    )

    proje_turu = proje["proje_turu"]

    if isinstance(proje_turu, list):
        proje_turu = ", ".join(proje_turu)

    bilgiler = [
        ["Alan", "Bilgi"],
        ["Proje adı", metin(proje["proje_adi"])],
        ["Proje türü", metin(proje_turu)],
        ["Ekip büyüklüğü", metin(proje["ekip_buyuklugu"])],
        ["Proje süresi", metin(
            f"{proje['sure_hafta']} hafta"
        )],
        ["Bütçe", metin(f"{proje['butce_tl']} TL")],
        ["Teknolojiler", metin(proje["teknolojiler"])],
        ["Açıklama", metin(proje["aciklama"])],
        ["Kısıtlar", metin(proje["kisitlar"])]
    ]

    icerik.append(
        tablo_olustur(bilgiler, [120, 400])
    )

    # 2. Genel risk değerlendirmesi
    icerik.append(
        Paragraph(
            "2. Genel Risk Değerlendirmesi",
            alt_baslik
        )
    )

    icerik.append(
        metin(
            f"Genel risk skoru: "
            f"{analiz['genel_skor']}/100"
        )
    )

    icerik.append(
        metin(f"Toplam risk sayısı: {len(riskler)}")
    )

    for seviye in ["Yüksek", "Orta", "Düşük"]:

        sayi = sum(
            r["risk_seviyesi"] == seviye
            for r in riskler
        )

        icerik.append(
            metin(f"{seviye} risk sayısı: {sayi}")
        )

    # 3. Risk listesi
    icerik.append(
        Paragraph("3. Risk Listesi", alt_baslik)
    )

    risk_tablosu = [[
        "Risk Adı", "Kategori",
        "Olasılık", "Etki", "Puan", "Seviye"
    ]]

    for risk in riskler:

        risk_tablosu.append([
            metin(risk["risk_adi"]),
            metin(risk["kategori"]),
            str(risk["olasilik"]),
            str(risk["etki"]),
            str(risk["risk_puani"]),
            risk["risk_seviyesi"]
        ])

    icerik.append(
        tablo_olustur(
            risk_tablosu,
            [170, 130, 60, 40, 45, 75]
        )
    )

    # 4. Risk matrisi
    icerik.append(
        Paragraph("4. 5x5 Risk Matrisi", alt_baslik)
    )

    matris_verileri = [
        ["Olasılık / Etki", "1", "2", "3", "4", "5"]
    ]

    matris_stilleri = [
        ("FONTNAME", (0, 0), (-1, -1), "Arial"),
        ("FONTNAME", (0, 0), (-1, 0), "ArialBold"),
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#17324D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 1, colors.white),
        ("FONTSIZE", (0, 0), (-1, -1), 10)
    ]

    for satir, olasilik in enumerate(
        [5, 4, 3, 2, 1], start=1
    ):

        hucreler = [str(olasilik)]

        for etki in range(1, 6):

            puan = olasilik * etki

            adet = sum(
                r["olasilik"] == olasilik
                and r["etki"] == etki
                for r in riskler
            )

            hucreler.append(
                f"{puan}\n{adet} risk"
            )

            if puan >= 15:
                renk = "#FCA5A5"
            elif puan >= 8:
                renk = "#FCD34D"
            else:
                renk = "#86EFAC"

            matris_stilleri.append((
                "BACKGROUND",
                (etki, satir),
                (etki, satir),
                colors.HexColor(renk)
            ))

        matris_verileri.append(hucreler)

    matris = Table(
        matris_verileri,
        colWidths=[120, 80, 80, 80, 80, 80],
        rowHeights=[30, 42, 42, 42, 42, 42]
    )

    matris.setStyle(
        TableStyle(matris_stilleri)
    )

    icerik.append(matris)

    icerik.append(
        metin(
            "Düşük: 1-7 | Orta: 8-14 | Yüksek: 15-25"
        )
    )

    # 5. Risk detayları ve çözüm önerileri
    icerik.append(
        Paragraph(
            "5. Risk Detayları ve Çözüm Önerileri",
            alt_baslik
        )
    )

    for sira, risk in enumerate(riskler, start=1):

        icerik.append(
            Paragraph(
                escape(
                    f"{sira}. {risk['risk_adi']} "
                    f"({risk['risk_puani']}/25)"
                ),
                alt_baslik
            )
        )

        icerik.append(
            metin(f"Kategori: {risk['kategori']}")
        )

        icerik.append(
            metin(f"Açıklama: {risk['aciklama']}")
        )

        icerik.append(
            metin(
                f"Olasılık: {risk['olasilik']} | "
                f"Etki: {risk['etki']} | "
                f"Seviye: {risk['risk_seviyesi']}"
            )
        )

        icerik.append(
            metin(f"Gerekçe: {risk['gerekce']}")
        )

        icerik.append(
            metin(
                f"Çözüm önerisi: "
                f"{risk['cozum_onerisi']}"
            )
        )

        icerik.append(Spacer(1, 8))

    # 6. Değerlendirme notu
    icerik.append(
        Paragraph("6. Değerlendirme Notu", alt_baslik)
    )

    icerik.append(
        metin(
            "Bu rapor yapay zekâ destekli risk "
            "değerlendirmesine dayanmaktadır. "
            "Risk puanı, olasılık ve etki değerlerinin "
            "çarpımı ile hesaplanmıştır. Genel risk "
            "skoru bir başarısızlık yüzdesi değildir. "
            "Sonuçlar uzman değerlendirmesi ile "
            "desteklenmelidir."
        )
    )

    # Sayfa numaraları
    def sayfa_altligi(canvas, doc):

        canvas.setFont("Arial", 9)

        canvas.setFillColor(colors.grey)

        canvas.drawString(
            35, 20, "RiskAI | Risk Analiz Raporu"
        )

        canvas.drawRightString(
            A4[0] - 35,
            20,
            f"Sayfa {doc.page}"
        )

    belge.build(
        icerik,
        onFirstPage=sayfa_altligi,
        onLaterPages=sayfa_altligi
    )

    buffer.seek(0)

    return buffer.getvalue()
