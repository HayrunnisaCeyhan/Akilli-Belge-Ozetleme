# AKILLI BELGE ÖZETLEME

Streamlit ve Google Gemini API kullanarak PDF ve TXT belgelerini seçilen özetleme stiline göre özetleyen web uygulaması.

## Özellikler

- **Dosya Yükleme:** `.pdf` ve `.txt` formatındaki belgeleri yükleme desteği
- **Özetleme Stilleri:** *Kısa & Öz*, *Maddeler Halinde* ve *Detaylı Özet* seçenekleri
- **Özet İndirme:** Oluşturulan özeti tek tıkla indirme imkânı
- **Modüler Yapı:** Arayüz (`app.py`) ve belge okuma / Gemini entegrasyonu (`utils.py`) ayrımı

## Teknolojiler

- Python
- Streamlit
- Google Gemini API
- `python-dotenv`

### Kurulum ve Çalıştırma

1. Depoyu klonlayın ve proje klasörüne girin.
2. Gerekli paketleri import edin.
   - streamlit
   - google-genai
   - dotenv
3. Proje kökünde bir secret.env dosyası oluşturun ve API Key'inizi ekleyin.
   - GEMINI_API_KEY=api_anahtariniz 
4. Uygulamayı başlatın.
   - python -m streamlit  run dosyaadi.py 