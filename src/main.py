import cv2
import os
import easyocr
import re
import pandas as pd  # Veriyi kaydetmek için gerekli

# --- 1. AYARLAR VE KLASÖR YAPISI ---
script_dir = os.path.dirname(os.path.abspath(__file__))
# Resmin yolu
img_path = os.path.join(script_dir, "..", "img", "fis.jpg")

# Kayıt yapılacak klasörün yolu (src klasörünün bir üstüne 'kayit' diye açar)
kayit_klasoru = os.path.join(script_dir, "..", "kayit")

# Eğer 'kayit' klasörü yoksa oluştur, varsa hata verme (exist_ok=True)
os.makedirs(kayit_klasoru, exist_ok=True)

# --- 2. GPU İLE OCR MOTORU BAŞLATMA ---
print("🚀 OCR Motoru GPU ile başlatılıyor...")
reader = easyocr.Reader(['tr', 'en'], gpu=True) # Senin istediğin gibi GPU aktif

# --- 3. ANALİZ FONKSİYONU ---
def fis_analiz_et(resim_yolu):
    print(f"📸 İşleniyor: {resim_yolu}")
    
    image = cv2.imread(resim_yolu)
    image_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # OCR Okuması
    sonuc = reader.readtext(image_gray)
    
    # Sadece metinleri al
    parsed_text = [item[1] for item in sonuc]
    full_text = " ".join(parsed_text)
    
    print(f"📄 Okunan Metin Uzunluğu: {len(full_text)} karakter")

    # A) MARKET ADI (Basit yöntem: ilk satır)
    market_adi = parsed_text[0] if parsed_text else "Bilinmiyor"

    # B) TARİH BULMA (Senin Regex kodun)
    tarih = "Bulunamadı"
    date_pattern = r'\d{2}\s*[./-]\s*\d{2}\s*[./-]\s*\d{4}'
    dates = re.findall(date_pattern, full_text)
    if dates:
        tarih = dates[0].replace(" ", "")
        print(f"✅ Tarih Bulundu: {tarih}")

    # C) TUTAR BULMA (Senin Filtreleme Kodun)
    toplam_tutar = 0.0
    tutar_adaylari = []

    for i, text in enumerate(parsed_text):
        text_upper = text.upper()
        
        if "TOP" in text_upper or "TUT" in text_upper:
            if i + 1 < len(parsed_text):
                next_text = parsed_text[i+1]
                
                # Nokta/virgül filtresi
                if '.' not in next_text and ',' not in next_text:
                    continue

                clean_price = next_text.replace('tl', '').replace('TL', '').replace('*', '').replace(',', '.').strip()
                
                try:
                    fiyat = float(clean_price)
                    tutar_adaylari.append(fiyat)
                    print(f"🔎 Aday: '{text}' -> {fiyat}")
                except:
                    continue

    if tutar_adaylari:
        toplam_tutar = max(tutar_adaylari)
        print(f"💰 KARAR VERİLEN TUTAR: {toplam_tutar} TL")
    else:
        print("❌ Fiyat bulunamadı.")
        
    # Veriyi sözlük olarak döndür
    return {
        "Market": market_adi,
        "Tarih": tarih,
        "Tutar": toplam_tutar
    }

# --- 4. ÇALIŞTIRMA VE KAYDETME ---
analiz_sonucu = fis_analiz_et(img_path)

# Pandas DataFrame oluştur
df = pd.DataFrame([analiz_sonucu])

# Dosyayı 'kayit' klasörüne kaydet
dosya_yolu = os.path.join(kayit_klasoru, "fis_dokumu.csv")

# Dosya varsa üzerine yazmasın, eklesin (append modu) ister misin?
# Şimdilik direkt üzerine yazıyoruz (mode='w'). Eklensin istersen mode='a' yaparız.
df.to_csv(dosya_yolu, index=False, encoding='utf-8-sig')

print(f"\n💾 Veri şuraya kaydedildi: {dosya_yolu}")