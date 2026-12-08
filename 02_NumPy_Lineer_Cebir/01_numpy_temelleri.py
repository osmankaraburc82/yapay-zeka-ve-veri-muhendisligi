import numpy as np

sicakliklar = np.array([
    [20.0, 22.5, 25.0, 21.0],  
    [24.0, 27.5, 29.0, 23.5],  
    [18.0, 19.5, 21.0, 17.5]   
])
print("boyut:",sicakliklar.shape)



yeni_sicakliklar=sicakliklar+2
print("yeni sıcaklıklar:",yeni_sicakliklar)



gunluk_ortalama=np.mean(sicakliklar,axis=1)
print("günlük ortalama sıcaklık:",gunluk_ortalama)



yuksek_sicakliklar=yeni_sicakliklar[yeni_sicakliklar>25]
print("25 dereceden büyük sıcaklıklar:",yuksek_sicakliklar)