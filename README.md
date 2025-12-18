# 🧾 Akıllı Fiş Okuyucu ve Gider Takip Sistemi (OCR Project)
Bu proje, market fişlerini ve faturaları analiz ederek **Düzensiz Veriyi (Unstructured Data)**, **Düzenli Veriye (Structured Data)** dönüştüren yapay zeka destekli bir görüntü işleme uygulamasıdır. 
Kullanıcı arayüzü üzerinden yüklenen fiş görüntüsü işlenir, Tarih, Market Adı ve Toplam Tutar bilgileri ayıklanır ve otomatik olarak bir veritabanına (CSV) kaydedilir.

## 🚀 Projenin Amacı
Bilgisayarlı görü (Computer Vision) ve Doğal Dil İşleme (NLP) tekniklerini kullanarak manuel veri girişini ortadan kaldırmak. Özellikle:
* Görüntü üzerindeki metinleri doğrulukla okumak.
* Karmaşık fiş yapısı içinden sadece gerekli verileri (Fiyat, Tarih) filtrelemek.
* Kişisel harcamaları dijital ortamda otomatik arşivlemek.

## 🛠️ Kullanılan Teknolojiler ve Kütüphaneler
Bu proje **Python** dili ile geliştirilmiştir.
| Teknoloji | Amaç |
| --- | --- |
| **EasyOCR** | Derin öğrenme tabanlı metin tanıma (Optical Character Recognition). GPU desteği ile hızlı okuma sağlar. |
| **OpenCV** | Görüntü ön işleme (Gri tonlama, gürültü azaltma) ve görüntü formatı dönüşümleri. |
| **Streamlit** | Kullanıcı dostu web arayüzü oluşturma ve veri görselleştirme. |
| **Pandas** | Verilerin tablo haline getirilmesi, CSV işlemleri ve veri analizi. |
| **Regular Expressions (Regex)** | Okunan ham metin içerisinden tarih ve para formatlarının ayıklanması. |

## 📂 Proje Yapısı
```text
Fiş_Takip_Sistemi/
├── img/                # Test amaçlı örnek fiş görselleri
├── kayit/              # Veritabanı klasörü (Otomatik oluşur)
│   └── fis_dokumu.csv  # Tüm harcamaların tutulduğu Excel/CSV dosyası
├── src/                # Kaynak kodlar
│   └── app.py          # Ana uygulama dosyası
└── README.md           # Proje dokümantasyonu

```

## ⚙️ Nasıl Çalışır? (Algoritma Mantığı)
1. **Görüntü İşleme:** Yüklenen fiş fotoğrafı `OpenCV` ile BGR formatından Gri Tonlamaya (Grayscale) çevrilir. Bu, OCR başarısını artırır.
2. **OCR (Metin Tanıma):** `EasyOCR` kütüphanesi (PyTorch tabanlı), GPU hızlandırması kullanarak görseldeki tüm metinleri koordinatlarıyla birlikte çıkarır.
3. **Veri Ayıklama (Parsing):**
* **Market Adı:** Fişin en üst satırı genellikle market adıdır.
* **Tarih:** `Regex` kullanılarak `XX.XX.XXXX` formatındaki tarih kalıpları taranır.
* **Tutar:** Algoritma, "TOPLAM", "TUTAR" gibi anahtar kelimeleri arar. Yanıltıcı barkod numaralarını ve KDV oranlarını elemek için "Nokta/Virgül İçerme" filtresi uygular ve en olası en yüksek tutarı seçer.


4. **Kayıt:** Analiz edilen veri, `Pandas` kullanılarak `kayit/fis_dokumu.csv` dosyasına eklenir (Append Mode).
## 💻 Kurulum ve Çalıştırma
Projenin çalışması için gerekli kütüphaneleri yükleyin:
```bash
pip install easyocr streamlit opencv-python pandas numpy
```
Uygulamayı başlatmak için terminalde şu komutu çalıştırın:
```bash
streamlit run src/app.py
```
Projeyi GitHub'a yüklerken, arayüzün çalıştığı anın bir ekran görüntüsünü (screenshot) alıp `README.md` dosyasının içine koyarsan projenin etkisi 10 kat artar. İnsanlar kodu okumadan önce "Bu neye benziyor?" diye bakarlar.

Eline sağlık, harika bir iş çıkardın! Başka bir isteğin var mı?
