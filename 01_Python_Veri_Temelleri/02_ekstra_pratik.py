# Modül 1 - Ders 2 Pekiştirme: Öğrenci Sınav Analizi

ogrenciler = [
    {"ad": "Ahmet", "vize": 45, "final": 50},
    {"ad": "Zeynep", "vize": 80, "final": 90},
    {"ad": "Mehmet", "vize": 60, "final": 70},
    {"ad": "Elif", "vize": 30, "final": 40},
    {"ad": "Can", "vize": 95, "final": 85}
]


gecenler = [ogrenci["ad"]for ogrenci in ogrenciler if ogrenci["final"]>=60] 

print("Finali 60+ Olanlar:", gecenler)


ortalamalar = [ogr["vize"] * 0.4 + ogr["final"] * 0.6 for ogr in ogrenciler]

print("Dönem Ortalamaları:", ortalamalar)

vize_sirali = sorted(ogrenciler,key=lambda x:x["vize"]) 
print("Vizeye Göre Sıralı:", vize_sirali)