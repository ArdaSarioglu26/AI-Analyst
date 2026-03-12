# 🤖 AI Data Analyst

Doğal dilde sorulan soruları otomatik olarak SQL sorgusuna çevirip veritabanından sonuç getiren yapay zeka destekli veri analiz aracı.

## 🎯 Proje Amacı

"En çok bahşiş hangi gün verildi?" gibi sıradan bir Türkçe ya da İngilizce soruyu yazarak veritabanınızı sorgulamanızı sağlar. Kod bilgisi gerektirmez.

## 🛠️ Teknoloji Yığını

| Katman | Teknoloji |
|--------|-----------|
| Arayüz | [Streamlit](https://streamlit.io/) |
| AI Orkestrasyon | [LangChain](https://www.langchain.com/) |
| Dil Modeli | [Google Gemini 1.5 Flash](https://deepmind.google/technologies/gemini/) |
| Veritabanı | SQLite (`restaurant.db`) |
| Veri Seti | [Seaborn Tips Dataset](https://github.com/mwaskom/seaborn-data) |

## 📁 Dosya Yapısı

```
AI_Analist/
├── app.py              # Ana uygulama (Streamlit arayüzü + SQL Agent)
├── data_setup.py       # Veriyi internetten çekip SQLite'a aktarır
├── requirements.txt    # Python bağımlılıkları
├── .env                # API anahtarları (GitHub'a gönderilmez!)
├── .env.example        # .env şablonu (paylaşılabilir)
├── .gitignore          # Git dışında tutulacak dosyalar
├── SPRINT.md           # Proje görev listesi
└── restaurant.db       # Otomatik oluşturulan SQLite veritabanı
```

## 🚀 Kurulum

### 1. Depoyu Klonla
```bash
git clone <repo-url>
cd AI_Analist
```

### 2. Sanal Ortam Oluştur ve Aktifleştir

**Windows (PowerShell):**
```powershell
python -m venv venv
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Bağımlılıkları Yükle
```bash
pip install -r requirements.txt
```

### 4. API Anahtarını Ayarla
`.env.example` dosyasını kopyalayarak `.env` oluştur:
```bash
cp .env.example .env
```
`.env` dosyasını aç ve `GOOGLE_API_KEY` değerini kendi anahtarınla değiştir.

> Google Gemini API anahtarı için: [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Veritabanını Oluştur
```bash
python data_setup.py
```

### 6. Uygulamayı Başlat
```bash
streamlit run app.py
```

Tarayıcında `http://localhost:8501` adresi otomatik açılacaktır.

## 💡 Örnek Sorgular

Arayüzdeki metin kutusuna şunları yazabilirsiniz:

- `What is the average tip per day?`
- `Who tips more, males or females?`
- `Show me the top 5 highest bills.`
- `How many smokers are in the dataset?`
- `What day had the most total sales?`

## 🗄️ Veritabanı Şeması

**Tablo: `sales`**

| Sütun | Tip | Açıklama |
|-------|-----|----------|
| `total_bill` | REAL | Toplam hesap tutarı |
| `tip` | REAL | Verilen bahşiş miktarı |
| `sex` | TEXT | Müşteri cinsiyeti (Male/Female) |
| `smoker` | TEXT | Sigara içen mi? (Yes/No) |
| `day` | TEXT | Gün (Sun, Sat, Thur, Fri) |
| `time` | TEXT | Öğün (Lunch/Dinner) |
| `size` | INTEGER | Masadaki kişi sayısı |

## ⚙️ Çevre Değişkenleri

| Değişken | Açıklama |
|----------|----------|
| `GOOGLE_API_KEY` | Google Gemini API anahtarı |

## 🐛 Bilinen Sorunlar ve Çözümleri

**PowerShell ExecutionPolicy Hatası:**
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**`restaurant.db` bulunamadı hatası:**
```bash
python data_setup.py
```
komutunu çalıştırarak veritabanını yeniden oluştur.

## 🗺️ Yol Haritası

Detaylı görev listesi için [SPRINT.md](SPRINT.md) dosyasına bakın.

## 📄 Lisans

Bu proje eğitim amaçlı geliştirilmiştir.
