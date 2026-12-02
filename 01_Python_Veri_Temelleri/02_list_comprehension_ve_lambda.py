# Modül 1 - Ders 2: List Comprehension ve Lambda Uygulaması

sepet = [
    {"urun": "Laptop", "fiyat": 30000, "kategori": "Elektronik"},
    {"urun": "Defter", "fiyat": 80, "kategori": "Kirtasiye"},
    {"urun": "Kulaklik", "fiyat": 1500, "kategori": "Elektronik"},
    {"urun": "Kalem", "fiyat": 40, "kategori": "Kirtasiye"},
    {"urun": "Monitor", "fiyat": 7500, "kategori": "Elektronik"}
]

pahali_urunler = [urun["urun"]for urun in sepet if urun["fiyat"]>1000]

print("1000 TL Üstü Ürünler:", pahali_urunler)



kdvli_fiyatlar = [f["fiyat"]*1.10 for f in sepet] 

print("KDV Dahil Fiyatlar:", kdvli_fiyatlar)



sirali_sepet = [sorted(sepet,key=lambda x:x["fiyat"], reverse=True)] 

print("Fiyata Göre Sıralı Sepet:", sirali_sepet)