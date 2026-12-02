# Modül 1 - Ders 3 Pekiştirme: Uçak Sensör Telemetri Sistemi
import json

# Uçağın pitot tüpü ve altimetresinden gelen ham irtifa (feet) verileri
ham_irtifa_verileri = ["10500", "12400", "SINYAL_KAYBI", "15800", "PARAZIT", "18200", "21000"]


gecerli_irtifalar = []
for veri in ham_irtifa_verileri:
    try:
        sayi = int(veri)
        gecerli_irtifalar.append(sayi)
    except ValueError:
        print("Sensör paraziti atlandı:", veri)

print("Temiz İrtifa Kayıtları (ft):", gecerli_irtifalar)


kara_kutu = {
    "ucak_kodu": "TC-JHK",
    "maksimum_irtifa": max(gecerli_irtifalar),
    "kayit_sayisi": len(gecerli_irtifalar),
    "irtifa_gecmisi": gecerli_irtifalar
}

with open("ucus_kara_kutu.json", "w", encoding="utf-8") as dosya:
    json.dump(kara_kutu, dosya, ensure_ascii=False, indent=4)


with open("ucus_kara_kutu.json", "r", encoding="utf-8") as dosya:
    okunan_kayit = json.load(dosya)

print("Kara Kutudan Okunan Maksimum İrtifa:", okunan_kayit["maksimum_irtifa"])