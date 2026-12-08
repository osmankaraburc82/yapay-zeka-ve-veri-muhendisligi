import json

ham_skorlar = [
    {"oyuncu": "Kaan", "skor": "1450"},
    {"oyuncu": "Ece", "skor": "BAGLANTI_KOPTU"},
    {"oyuncu": "Mert", "skor": "2100"},
    {"oyuncu": "Selin", "skor": "1850"},
    {"oyuncu": "Burak", "skor": "HATA"}
]


temiz_skorlar = []
for skorlar in ham_skorlar:
    try:
        sayi=int(skorlar["skor"])
        temiz_skorlar.append({"oyuncu": skorlar["oyuncu"], "skor": sayi})
    except ValueError:
     print("uyarı:",skorlar["oyuncu"])





ust_tur_oyunculari = [x["oyuncu"] for x in temiz_skorlar if x["skor"]>1500] 
print("üst tura geçenler",ust_tur_oyunculari)

liderlik_tablosu = sorted(temiz_skorlar,key=lambda x: x["skor"],reverse=True)

turnuva_ozeti = {
    "sampiyon": liderlik_tablosu[0]["oyuncu"],
    "ust_turdakiler": ust_tur_oyunculari,
    "sirali_tablo": liderlik_tablosu
}


with open("turnuva_sonucu.json","w",encoding="utf-8") as dosya:
    json.dump(turnuva_ozeti,dosya,ensure_ascii=False,indent=4)





with open("turnuva_sonucu.json","r",encoding="utf-8") as dosya:
   okunan_veri= json.load(dosya)



print("JSON'dan Okunan Şampiyon:", okunan_veri["sampiyon"])