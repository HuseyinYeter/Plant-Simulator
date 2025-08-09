import time

import random

class Bitki:
    def __init__(self,isim, tür, sağlıkdurumu, suseviyesi, gübreseviyesi, güneşihtiyacı):
        self.isim = isim
        self.tür = tür
        self.sağlıkdurumu = sağlıkdurumu
        self.suseviyesi = suseviyesi
        self.gübreseviyesi = gübreseviyesi
        self.güneşihtiyacı = güneşihtiyacı

gün = 1
def bitki_oluştur():
    tür = ["kaktüs","papatya","gül"]
    sağlık_durumu = ["iyi","kötü","normal"]
    su_seviyesi = ["az","ideal","çok"]
    gübre_seviyesi = ["az", "ideal", "çok"]
    güneş_ihtiyacı = ["az","orta","çok"]

    return Bitki(input("İsim: "),
                 random.choice(tür),
                 random.choice(sağlık_durumu),
                 random.choice(su_seviyesi),
                 random.choice(gübre_seviyesi),
                 random.choice(güneş_ihtiyacı))


def gün_geçir(bitki):
    global gün
    gün += 1

    su_durum = {"az": 0, "ideal": 1, "çok": 2}
    gübre_durum = {"az": 0, "ideal": 1, "çok": 2}

    su_level = su_durum.get(bitki.suseviyesi, 1)
    su_level = max(0, su_level - random.choice([0, 1]))
    bitki.suseviyesi = [k for k, v in su_durum.items() if v == su_level][0]

    gübre_level = gübre_durum.get(bitki.gübreseviyesi, 1)
    gübre_level = max(0, gübre_level - random.choice([0, 1]))
    bitki.gübreseviyesi = [k for k, v in gübre_durum.items() if v == gübre_level][0]

    if su_level == 0 or gübre_level == 0:
        bitki.sağlıkdurumu = "kötü"
    elif su_level == 1 and gübre_level == 1:
        bitki.sağlıkdurumu = "normal"
    else:
        bitki.sağlıkdurumu = "iyi"



def bitkiyi_sula(bitki):
    print(f"Bitki sulanıyor...")
    for x in reversed(range(5)):
        time.sleep(1)
    print("Sulama tamamlandı")

    if bitki.suseviyesi == "az":
        bitki.suseviyesi = "ideal"
    elif bitki.suseviyesi == "ideal":
        bitki.suseviyesi = "çok"
    elif bitki.suseviyesi == "çok":

        print(f"Çok su sebebiyle bitkin öldü.Oyun Bitti // Geçirdiğin Gün Sayısı : {gün}")
        exit()

def bitkiyi_güneşe_çıkart(bitki):
    print(f"Bitki güneşe çıkarılıyor...")
    for x in reversed(range(5)):
        time.sleep(1)
    print("Güneşe çıkarma tamamlandı ")

    if bitki.güneşihtiyacı == "az":
        print("Güneş ihtiyacı az olduğu için etkisi düşük.")
    else:
        print("Güneş ışığı bitkinin sağlığını iyileştirdi.")
        bitki.sağlıkdurumu = "iyi"


def bitkiyi_gübrele(bitki):
    print("Bitki gübreleniyor...")
    time.sleep(1)
    bitki.gübreseviyesi = "ideal"
    print("Gübreleme tamamlandı. Gübre seviyesi 'ideal' oldu.")


def main():

    bitki_create = input("Bitki oluşturmak için #1 çıkış için #2 : ")
    if bitki_create == "2":
        exit()

    bitki = bitki_oluştur()

    is_running = True
    while is_running:
        print("***** MENÜ ***** ")
        print(f"Gün Sayısı: {gün}")
        print(f"Bitki Adı: {bitki.isim}")
        print(f"Bitki Türü: {bitki.tür}")
        print(f"Bitki Sağlık Durumu : {bitki.sağlıkdurumu}")
        print(f"Bitki Su Seviyesi : {bitki.suseviyesi}")
        print(f"Bitki Güneş İhtiyacı : {bitki.güneşihtiyacı}")
        print(f"Bitki Gübre Seviyesi : {bitki.gübreseviyesi}")
        print()
        print("1.Gün geçirmek için")
        print("2.Su Eklemek için")
        print("3.Güneşe çıkarmak için")
        print("4.Gübre Eklemek için")
        print("5.Oyunu Kapat")

        seçenek = input("Ne yapmak istiyorsunuz: ")

        if seçenek == "1":
            gün_geçir(bitki)
        elif seçenek == "2":
            bitkiyi_sula(bitki)
        elif seçenek == "3":
            bitkiyi_güneşe_çıkart(bitki)
        elif seçenek == "4":
            bitkiyi_gübrele(bitki)
        elif seçenek == "5":
            is_running = False

if __name__ == '__main__':
    main()