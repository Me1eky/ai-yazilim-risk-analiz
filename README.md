
# RiskAI - AI Destekli Yazılım Risk Analiz Sistemi

## Projenin Amacı

Yazılım projelerinde ortaya çıkabilecek riskleri yapay zekâ
yardımıyla belirlemek, puanlamak ve çözüm önerileri sunmak.

## Sistem Özellikleri

- Yapay zekâ destekli risk analizi
- Olasılık ve etki tabanlı risk puanlama
- Genel proje risk skoru
- 5x5 risk matrisi
- Etkileşimli risk grafikleri
- Risklere özel çözüm önerileri
- SQLite veritabanı
- Geçmiş analizleri görüntüleme ve silme
- PDF rapor oluşturma
- Koyu tema desteği

## Kullanılan Teknolojiler

- Python
- Streamlit
- OpenAI API
- SQLite
- Pandas
- Plotly
- ReportLab
- Pytest

## Risk Hesaplama Yöntemi

Risk Puanı = Olasılık x Etki

Olasılık ve etki değerleri 1-5 arasındadır.

| Risk Puanı | Risk Seviyesi |
|---|---|
| 1-7 | Düşük |
| 8-14 | Orta |
| 15-25 | Yüksek |

## Kurulum

Python kurulu olmalıdır.

    python -m venv venv
    venv\Scripts\activate
    python -m pip install -r requirements.txt

Ana dizinde .env dosyası oluşturularak OpenAI API
anahtarı tanımlanmalıdır.

    OPENAI_API_KEY=YOUR_API_KEY

## Uygulamayı Çalıştırma

    python -m streamlit run app.py

## Testler

    python -m pytest test_risk_engine.py test_database.py -v

- Risk hesaplama testleri: 19/19 başarılı
- Veritabanı testleri: 6/6 başarılı
- Toplam: 25/25 başarılı

## Geliştirici

Melek Terzi

Bilgisayar Mühendisliği

## Değerlendirme Notu

Yapay zekâ tarafından oluşturulan risk değerlendirmeleri
tahmin niteliğindedir. Genel risk skoru, projenin
başarısızlık olasılığını ifade etmez.
