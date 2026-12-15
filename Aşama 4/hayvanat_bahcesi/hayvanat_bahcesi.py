class Hayvan:
    def __init__(self, tur, adi, yasi):
        self.tur = tur
        self.adi = adi
        self.yasi = yasi

    def tur_belirt(self):
        print(f"Ben bir {self.tur}'ım, Adım {self.adi}!")

    def ses_cikar(self):
        raise NotImplementedError("Alt sınıf yazmalı")

    def saldir(self):
        raise NotImplementedError("Alt sınıf yazmalı")


class Mamut(Hayvan):
    def __init__(self):
        super().__init__("Mamut", "Mamutcan", 3)

    def ses_cikar(self):
        print(f"{self.adi}: Muaaaaaa! (yer sarsılıyor)")

    def saldir(self):
        print(f"{self.adi}: Saldırır!")


class Kedi(Hayvan):
    def __init__(self):
        super().__init__("Kedi", "Kedisu", 2)

    def ses_cikar(self):
        print(f"{self.adi}: Miyavvv")

    def saldir(self):
        print(f"{self.adi}: Saldırmaya Çalışır!")


hayvanlar = [Mamut(), Kedi()]

while True:
    print("\n0- Çıkış")
    for i, h in enumerate(hayvanlar, 1):
        print(f"{i}- {h.tur}")

    try:
        secim = int(input("Bir hayvan seç: "))
    except ValueError:
        print("Sayı girmelisin!")
        continue

    if secim == 0:
        print("Görüşürüz!")
        break
    if not 1 <= secim <= len(hayvanlar):
        print("Öyle bir hayvan yok.")
        continue

    hayvan = hayvanlar[secim - 1]
    print("1- Türünü ve Adını Öğren\n2- Sesini Duy\n3- Saldır!!")

    try:
        eylem = int(input("Seçim: "))
    except ValueError:
        print("Sayı girmelisin!")
        continue

    if eylem == 1:
        hayvan.tur_belirt()
    elif eylem == 2:
        hayvan.ses_cikar()      # polimorfizm: hangi hayvansa onunki çalışır
    elif eylem == 3:
        hayvan.saldir()
    else:
        print("Öyle bir eylem yok.")