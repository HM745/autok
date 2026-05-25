import osztaly

def beolvasas():
    with open ("auto.txt", "r", encoding="utf-8") as f:
        sorok = f.readlines()
    return sorok

def obj_lista(lista:list) -> list[osztaly.Auto]:
    adatok = []
    for i in range(1, len(lista)):
        sorok = lista[i].strip().split("$")
        autok = osztaly.Auto(
            sorok[0],
            sorok[1]
        )
        adatok.append(autok)
    return adatok

def flotta(autok:list[osztaly.Auto]):
    db = 0 
    for i in range(len(autok)):
        db += 1
    return db

def legfiatalabb(fiatal:list[osztaly.Auto]):
    min_index = 0
    for i in range(len(fiatal)):
        if fiatal[min_index].gyartas < fiatal[i].gyartas:
            min_index = i
    return fiatal[min_index].nev, fiatal[min_index].gyartas

def osszegzes(atlag:list[osztaly.Auto]):
    lista = []
    for i in range(len(atlag)):
        kor = 2026 - atlag[i].gyartas
        lista.append(kor)
    osszeg = 0
    for i in lista:
        osszeg += i
    return round(osszeg / len(lista), 2)

def teljes():
    sorok = beolvasas()
    obj = obj_lista(sorok)
    autok_szama = flotta(obj)
    print("III/Flotta:")
    print(f"\tAz autók száma: {autok_szama}")
    fiatal,gyartasi_ev = legfiatalabb(obj)
    print("III/Legfiatalabb:")
    print(f"\tA legfiatalabb autó: {fiatal} ({gyartasi_ev})")
    atlag = osszegzes(obj)
    print("III/Átlag kor:")
    print(f"\t Az autók átlagos kora: {atlag}")
