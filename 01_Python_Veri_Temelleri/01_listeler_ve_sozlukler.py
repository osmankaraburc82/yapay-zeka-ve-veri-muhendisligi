sunucular = [
    {"sunucu_id": "SRV-1", "konum": "Istanbul", "cpu_kullanim": [45, 50, 48], "durum": "online"},
    {"sunucu_id": "SRV-2", "konum": "Ankara", "cpu_kullanim": [92, 95], "durum": "online"},
    {"sunucu_id": "SRV-3", "konum": "Izmir", "cpu_kullanim": [], "durum": "offline"},
    {"sunucu_id": "SRV-4", "konum": "Bursa", "cpu_kullanim": [30, 35, 32, 31], "durum": "online"}
]


online_sunucular = []
for sunucu in sunucular:
    if sunucu["durum"]=="online":
        online_sunucular.append(sunucu["sunucu_id"])


print("Online Sunucular:", online_sunucular)



olcum_raporu = {}
for sunucu in sunucular:
    isim = sunucu["sunucu_id"]
    CPU_adedi = len(sunucu["cpu_kullanim"])
    olcum_raporu[isim] = CPU_adedi

print("Ölçüm Raporu:", olcum_raporu)

cpu_olcumu_olmayan = []
for sunucu in sunucular:
    if len(sunucu["cpu_kullanim"]) == 0:
        cpu_olcumu_olmayan.append(sunucu["konum"])

print("Ölçüm olmayan konumlar:", cpu_olcumu_olmayan)


for sunucu in sunucular:
    if sunucu["sunucu_id"] == "SRV-2":
        sunucu["cpu_kullanim"].append(98)

print("Güncel SRV-2:", sunucular[1])