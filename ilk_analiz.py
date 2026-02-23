"""
PROJE: Aylik Satis Analizi

Bu projede 3 aylik satis verisi analiz edilmistir.
- Ortalama satis hesaplanmistir.
- En yuksek ve en dusuk ay bulunmustur.
- Subat-Mart arasi yuzde degisim hesaplanmistir.
"""

# Aylik Satis Analizi

# 1. Verileri olusturuyoruz
aylar = ["Ocak", "Subat", "Mart"]
satislar = [100, 120, 90]

# 2. Ortalama hesaplama
ortalama = sum(satislar) / len(satislar)

# 3. En yuksek satisi bulma
en_yuksek = max(satislar)
en_yuksek_ay = aylar[satislar.index(en_yuksek)]

# 4. Sonuclari yazdirma
print("Ortalama satis:", ortalama)
print("En yuksek satis:", en_yuksek, "-", en_yuksek_ay)

en_dusuk = min(satislar)
en_dusuk_ay = aylar[satislar.index(en_dusuk)]

print("En dusuk satis:", en_dusuk, "-", en_dusuk_ay)
degisim = ((satislar[2] - satislar[1]) / satislar[1]) * 100
print("Subat'tan Mart'a yuzde degisim:", degisim)
# ANALIZ SONUCU:
# Subat ayi en yuksek satisin oldugu aydir.
# Mart ayinda satislar %25 oraninda dusmustur.
# Bu dusus kritik seviyededir ve sebebi arastirilmalidir.