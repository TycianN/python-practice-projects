class Kitap:
    def __init__(self,ad,yazar):
        self.ad = ad
        self.yazar = yazar
        self.odunc_alan = None

class Uye:
    def __init__(self,ad):
        self.ad = ad
        self.kitaplar = []

class Kutuphane:
    def __init__(self):
        self.kitaplar = []
        self.uyeler = []

    def kitap_ekle(self,kitap):
        self.kitaplar.append(kitap)

    def uye_ekle(self,uye):
        self.uyeler.append(uye)

    def odunc_ver(self,kitap,uye):
        if kitap.odunc_alan is not None:
            print(f"{kitap.ad} Zaten {kitap.odunc_alan.ad} Adlı Üyede.")
            return
        kitap.odunc_alan = uye
        uye.kitaplar.append(kitap)

    def iade_al(self,kitap):
        if kitap.odunc_alan is  None:
            print("kitap zaten kimsede değil.")
            return
        kitap.odunc_alan.kitaplar.remove(kitap)
        kitap.odunc_alan = None
        print(f"{kitap.ad} geri alındı")
            


    def listele(self):
        for kitap in self.kitaplar:
            if kitap.odunc_alan is None:
                print(f"{kitap.ad} - rafta")
            else:
                print(f"{kitap.ad} - {kitap.odunc_alan.ad} adlı üyede.")


kutuphane = Kutuphane()
kitap = Kitap("Dune", "Frank Herbert")
uye = Uye("Ali")
kutuphane.kitap_ekle(kitap)
kutuphane.uye_ekle(uye)
kutuphane.odunc_ver(kitap,uye)

kutuphane.listele()
kutuphane.iade_al(kitap)
kutuphane.listele()