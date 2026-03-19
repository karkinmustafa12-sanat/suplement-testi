# supplement_quiz_aciklamali.py
print("💪 Supplement Önerici Teste Hoş Geldin!")
print("Cevaplar: Evet (e), Hayır (h), Bazen (b)\n")

# Supplementler ve açıklama metinleri
supplementler = {
    "preworkout": 0,
    "gainer": 0,
    "creatin": 0,
    "yulaf_unu": 0,
    "protein_tozu": 0,
    "bcaa": 0,
    "electrolit": 0
}

aciklamalar = {
    "preworkout": "Spor öncesi enerji ve odaklanmayı artırır.",
    "gainer": "Hızlı kilo almak ve ekstra kalori almak için kullanılır.",
    "creatin": "Kas gücünü ve performansını artırır.",
    "yulaf_unu": "Günlük karbonhidrat ihtiyacını karşılamana yardımcı olur.",
    "protein_tozu": "Kas yapımı ve toparlanma için protein sağlar.",
    "bcaa": "Egzersiz sonrası kas ağrılarını azaltır ve toparlanmayı hızlandırır.",
    "electrolit": "Sıvı ve mineral dengesini korur, yorgunluğu önler."
}

# Sorular listesi
sorular = [
    ("Spor öncesi enerjiye ihtiyaç duyuyor musun?", "preworkout"),
    ("Hızlı kilo almak istiyor musun?", "gainer"),
    ("Güç ve kas artışı hedefliyor musun?", "creatin"),
    ("Daha fazla karbonhidrat almak istiyor musun?", "yulaf_unu"),
    ("Protein alımını artırman gerekiyor mu?", "protein_tozu"),
    ("Egzersiz sırasında kas ağrılarını azaltmak istiyor musun?", "bcaa"),
    ("Sıvı ve elektrolit dengesine dikkat ediyor musun?", "electrolit"),
    ("Uzun süreli spor yaparken yorgunluk hissediyor musun?", "preworkout"),
    ("Kilo almakta zorlanıyor musun?", "gainer"),
    ("Yoğun ağırlık çalışması yapıyor musun?", "creatin"),
    ("Günlük öğünlerinde yeterli karbonhidrat almıyor musun?", "yulaf_unu"),
    ("Kas yapmayı hedefliyor musun?", "protein_tozu"),
    ("Egzersiz sonrası toparlanmanı hızlandırmak ister misin?", "bcaa"),
    ("Terleme ile mineraller kaybediyor musun?", "electrolit"),
    ("Antrenman öncesi motivasyona ihtiyacın var mı?", "preworkout"),
    ("Kilo alımı için ekstra kaloriye ihtiyaç duyuyor musun?", "gainer"),
    ("Yoğun spor sonrası performansını artırmak ister misin?", "creatin"),
    ("Kahvaltıda yeterince enerji alamıyor musun?", "yulaf_unu"),
    ("Günlük protein ihtiyacını karşılamıyor musun?", "protein_tozu"),
    ("Uzun süre egzersiz sonrası kaslarını korumak ister misin?", "bcaa")
]

cevap_deger = {"e": 2, "b": 1, "h": 0}

# Soruları sor ve puanları güncelle
for soru, supplement in sorular:
    while True:
        cevap = input(soru + " (e/h/b): ").lower()
        if cevap in ["e", "h", "b"]:
            supplementler[supplement] += cevap_deger[cevap]
            break
        else:
            print("Hatalı cevap! Lütfen e, h veya b gir.")

# Sonuçları hesapla ve açıklamalı yazdır
print("\n🎯 Test Sonuçları:")

for sup, puan in supplementler.items():
    if puan >= 5:
        durum = "Almanı öneriyoruz"
    elif puan >= 3:
        durum = "Kullanabilirsin"
    else:
        durum = "Şu an gerekli değil"
    print(f"- {sup.replace('_', ' ').title()}: {durum} → {aciklamalar[sup]}")
