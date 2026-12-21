import random
import time
from collections import deque
from datetime import datetime

LOG_DOSYASI = "log.txt"
GECIKME = 0.3
BOYUT = 10
ENGELLER = [(1, 2), (2, 2), (3, 5), (4, 1), (5, 5), (6, 3), (7, 7), (8, 2)]
robot = (0, 0)

yuk = False
gorev = False

adim = 0
durum = "BEKLEME"

YONLER = {
    "W": (-1,0),
    "A": (0,-1),
    "S": (1,0),
    "D": (0,1),
}

def log_yaz(mesaj):
    saat = datetime.now().strftime("%H:%M:%S")
    with open(LOG_DOSYASI, "a", encoding= "utf-8") as dosya:
        dosya.write(f"[{saat}] {mesaj}\n")

def durum_degistir(yeni_durum):
    global durum
    if durum != yeni_durum:
        log_yaz(f"Durum: {durum} -> {yeni_durum}")
        durum = yeni_durum        

def gecerli_mi(konum):
    satir, sutun = konum
    harita_icinde = 0 <= satir < BOYUT and 0 <= sutun < BOYUT
    return harita_icinde and konum not in ENGELLER

def en_kisa_yol(baslangic, hedef):
    kuyruk = deque([baslangic])
    nereden = {baslangic: None}

    while kuyruk:
        mevcut = kuyruk.popleft()
        if mevcut == hedef:
            break
        for ksatir, ksutun in YONLER.values():
            komsu = (mevcut[0] + ksatir, mevcut[1] + ksutun)
            if gecerli_mi(komsu) and komsu not in nereden:
                nereden[komsu] = mevcut
                kuyruk.append(komsu)

    if hedef not in nereden:
        return None

    yol = []
    adim_hucre = hedef
    while adim_hucre is not None:
        yol.append(adim_hucre)
        adim_hucre = nereden[adim_hucre]
    yol.reverse()
    return yol[1:]



def haritayi_yazdir():
    for satir in range(BOYUT):
        for sutun in range(BOYUT):
            hucre = (satir, sutun)
            if hucre == robot:
                print("R", end=" ")
            elif hucre in ENGELLER:
                print("#", end=" ")
            elif hucre == P and not yuk:
                print("P", end =" ")
            elif hucre == D:
                print("D", end=" ")
            else:
                print(".", end=" ")
        print()
    print(f"Durum: {durum} | Adim: {adim} | Konum: {robot}")  


def konuma_git(yeni, komut):
    global robot, adim
    robot = yeni
    adim += 1
    log_yaz(f"Komut: {komut} -> Konum {robot}")
    if durum == "BEKLEME":
        durum_degistir("YUKSUZ HAREKET")


def hareket_et(komut):
    global robot, adim
    ksatir, ksutun = YONLER[komut]
    satir, sutun = robot
    yeni = (satir + ksatir, sutun + ksutun)

    if not(0 <= yeni[0] < BOYUT and 0 <= yeni[1] < BOYUT):
        print("UYARI: Haritadan çikamazsin!")
        log_yaz(f"Komut: {komut} -> Reddedildi(harita disi, Konum{robot})")
        return
    if yeni in ENGELLER:
        print("UYARI: Engel var!")
        log_yaz(f"Komut: {komut} -> Reddedildi(engel), Konum {robot}")
        return
    robot = yeni
    adim += 1
    log_yaz(f"Komut: {komut} -> Konum {robot}")
    if durum == "BEKLEME":
        durum_degistir("YUKSUZ HAREKET")
        

    

def rastgele_engeller():
    bos = []
    for satir in range(BOYUT):
        for sutun in range(BOYUT):
            hucre = (satir, sutun)
            if hucre not in ENGELLER and hucre != (0,0):
                bos.append(hucre)
    return random.sample(bos,2)

P, D = rastgele_engeller()


def al():
    global yuk
    if yuk:
        print("UYARI: Yuk zaten alinmis")
        log_yaz("Komut: AL -> Reddedildi (yuk zaten alinmis)")
    elif robot != P:
        print("UYARI: Alma noktasinda degilsin")
        log_yaz(f"Komut: AL -> Reddedildi (P'de degil), Konum {robot}")
    else:
        yuk = True
        print("Yuk alindi")
        log_yaz(f"Komut: AL -> Yuk alindi, Konum {robot}")
        durum_degistir("YUKLU HAREKET")

def birak():
    global yuk, gorev
    if not yuk:
        print("UYARI: Robotta yuk yok!")
        log_yaz("Komut: BIRAK -> Reddedildi (yuk yok)")
    elif robot != D:
        print("UYARI: Bu noktada birakamazsin!")
        log_yaz(f"Komut: BIRAK -> Reddedildi (D'de degil), Konum {robot}")
    else:
        yuk = False
        gorev = True
        print("Yuk birakildi")
        log_yaz(f"Komut: BIRAK -> Yük birakildi, Konum {robot}")
        durum_degistir("GOREV TAMAMLANDI")

def yolu_yuru(yol):
    for i, hucre in enumerate(yol):
        time.sleep(GECIKME)
        konuma_git(hucre, "OTO")
        if i < len(yol) - 1:
            haritayi_yazdir()
def oto():
    print("Otomatik mod basladi...")
    log_yaz("Komut: OTO -> Otomatik mod başladi")

    if not yuk:
        yol = en_kisa_yol(robot, P)
        if yol is None:
            print("UYARI: Alma noktasina ulasilamiyor!")
            return
        yolu_yuru(yol)
        al()

    yol = en_kisa_yol(robot, D)
    if yol is None:
        print("UYARI: Birakma noktasina ulasilamiyor!")
        return
    yolu_yuru(yol)
    birak()



    
log_yaz("=== Program başladı ===")
log_yaz(f"Alma noktası P: {P}, Birakma noktasi D: {D}")

print("Komutlar: W A S D (hareket) | AL | BIRAK | OTO (otomatik) | Q (çikiş)")

haritayi_yazdir()

while True:
    komut = input("komut girin > ").strip().upper()
    if komut == "Q":
        print("cikis yapildi")
        log_yaz("Komut: Q -> Program kapandi")
        break
    elif komut == "OTO":
        oto()
    elif komut in YONLER:
        hareket_et(komut)
    elif komut == "AL":
        al()
    elif komut == "BIRAK":
        birak()
    else:
        print("!!!Gecersiz komut!!!")
        log_yaz(f"Komut: {komut} -> Gecersiz komut")

    haritayi_yazdir()

    if gorev:
        print("TEBRİKLER, gorevi tamamladiniz")
        print(f"toplam adim sayisi: {adim}")
        log_yaz(f"Görev tamamlandi. Toplam adim sayisi: {adim}")
        break
