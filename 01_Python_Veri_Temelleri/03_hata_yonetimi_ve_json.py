# Modül 1 - Ders 3: Hata Yönetimi ve JSON İşleme
import json

# Sahadan gelen kirli sıcaklık okumaları
ham_okumalar = ["24.5", "26.1", "HATA", "23.8", "SENSOR_YOK", "27.0"]


temiz_okumalar = []
for veri in ham_okumalar:
    try:
        sayi = float(veri)
        temiz_okumalar.append(sayi)
    except ValueError:
        print("Geçersiz veri atlandı:",veri)




print("Temiz Ölçümler:", temiz_okumalar)



rapor = {
    "gecerli_olcum_sayisi": len(temiz_okumalar),
    "degerler": temiz_okumalar
}
import json
with open("sensor_raporu.json", "w", encoding="utf-8") as dosya:
    json.dump(rapor, dosya, ensure_ascii=False, indent=4)




print("Rapor başarıyla JSON dosyasına kaydedildi.")