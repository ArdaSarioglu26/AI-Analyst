# AI Data Analyst — Sprint Görev Listesi

## Proje Hedefi
Doğal dilde sorulan soruları SQL sorgusuna çevirip veritabanından sonuç getiren bir yapay zeka analiz aracı geliştirmek.

---

## ✅ Sprint 0 — Tamamlanan Görevler (Mevcut Durum)

| # | Görev | Durum |
|---|-------|-------|
| 1 | Python sanal ortam (venv) kurulumu | ✅ Tamamlandı |
| 2 | `data_setup.py` — tips verisini SQLite'a aktarma | ✅ Tamamlandı |
| 3 | `app.py` — Streamlit + LangChain SQL Agent entegrasyonu | ✅ Tamamlandı |
| 4 | `.env` dosyasıyla API anahtarı yönetimi | ✅ Tamamlandı |
| 5 | `.gitignore` yapılandırması | ✅ Tamamlandı |

---

## 🔧 Sprint 1 — Temel Altyapı ve Kararlılık

| # | Görev | Öncelik | Durum |
|---|-------|---------|-------|
| 1.1 | `requirements.txt` dosyası oluştur | 🔴 Yüksek | ⬜ Yapılacak |
| 1.2 | `.env.example` şablon dosyası oluştur | 🔴 Yüksek | ⬜ Yapılacak |
| 1.3 | `README.md` hazırla | 🔴 Yüksek | ⬜ Yapılacak |
| 1.4 | PowerShell ExecutionPolicy hatasını çöz | 🔴 Yüksek | ⬜ Yapılacak |
| 1.5 | `st.cache_resource` ile agent'ı önbelleğe al (performans) | 🟡 Orta | ⬜ Yapılacak |
| 1.6 | `restaurant.db` yoksa otomatik oluştur (app.py başlangıcında) | 🟡 Orta | ⬜ Yapılacak |

---

## 🚀 Sprint 2 — Kullanıcı Arayüzü Geliştirme

| # | Görev | Öncelik | Durum |
|---|-------|---------|-------|
| 2.1 | Yan panel (sidebar) ile veritabanı şemasını göster | 🟡 Orta | ⬜ Yapılacak |
| 2.2 | Örnek soru butonları ekle (hızlı başlangıç için) | 🟡 Orta | ⬜ Yapılacak |
| 2.3 | Sorgu geçmişi bileşeni ekle (session_state ile) | 🟡 Orta | ⬜ Yapılacak |
| 2.4 | Sonuçları tablo formatında göster (st.dataframe) | 🟢 Düşük | ⬜ Yapılacak |
| 2.5 | Hata mesajlarını kullanıcı dostu hale getir | 🟡 Orta | ⬜ Yapılacak |

---

## 📊 Sprint 3 — Veri ve Analiz Özellikleri

| # | Görev | Öncelik | Durum |
|---|-------|---------|-------|
| 3.1 | Grafik/görselleştirme desteği ekle (Plotly/Altair) | 🟡 Orta | ⬜ Yapılacak |
| 3.2 | Kullanıcının kendi CSV dosyasını yükleyebilmesi | 🟢 Düşük | ⬜ Yapılacak |
| 3.3 | Oluşturulan SQL sorgusunu arayüzde göster | 🟡 Orta | ⬜ Yapılacak |
| 3.4 | Çoklu tablo desteği (veritabanı genişletme) | 🟢 Düşük | ⬜ Yapılacak |

---

## 🔒 Sprint 4 — Güvenlik ve Deployment

| # | Görev | Öncelik | Durum |
|---|-------|---------|-------|
| 4.1 | API anahtarı validasyonu (başlangıçta kontrol et) | 🔴 Yüksek | ⬜ Yapılacak |
| 4.2 | Streamlit Community Cloud'a deploy et | 🟢 Düşük | ⬜ Yapılacak |
| 4.3 | GitHub Actions ile CI/CD pipeline kur | 🟢 Düşük | ⬜ Yapılacak |

---

## 🐛 Bilinen Sorunlar

| # | Sorun | Çözüm |
|---|-------|-------|
| B1 | PowerShell ExecutionPolicy hatası (venv aktifleştirme) | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` komutu |
| B2 | Agent her Streamlit yenilenmesinde yeniden başlatılıyor | `st.cache_resource` decorator'ı ile çözülecek |

---

## Notlar
- Kodlar İngilizce, açıklamalar ve belgeler Türkçe ilerleyecek.
- Her sprint sonunda çalışan bir demo versiyonu hedefleniyor.
