import random 

def veletlen_szam():
    szam = random.randint(1,90)
    return szam

def lista():
    szamok = []
    for i in range(5):
        szamok.append(veletlen_szam())
    return szamok

def elvalasztas(szamok):
    szoveg = ""
    for i in range(len(szamok)):
        if i == len(szamok) -1:
            szoveg += str(szamok[i])
        else:
            szoveg += str(szamok[i]) + ";"
    return szoveg

def egyjegyuek_szama(szam):
    db = 0 
    for i in range (len(szam)):
        if szam[i] < 10:
            db += 1
    return db



def fajlba_iras(szam):
    with open ("szamok.txt", "w", encoding="utf-8") as f:
        f.write(f"Az egyjegyűek száma:{egyjegyuek_szama(szam)}")

def teljes():
    szamok = lista()
    elval = elvalasztas(szamok)
    print("II/A,B,C")
    print(f"\t{elval}")
    egy_jegy = egyjegyuek_szama(szamok)
    print("II/D,E")
    print(f"\tegyjegyűek száma:{egy_jegy}")
    fajl = fajlba_iras(szamok)