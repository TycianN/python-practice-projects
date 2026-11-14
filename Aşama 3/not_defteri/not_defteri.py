import os  # dosya/klasör işleri için lazım: klasör açma, listeleme, dosya silme, ekranı temizleme hep bunda
import time # 1.5 standart  # mesajlar okunabilsin diye araya koyduğum bekleme süresi, her yerde 1.5 sn kullandım



class Not_Defteri():  # bütün not işlerini tek bir sınıfın içine topladım, her işlem ayrı bir metot
    def temizle(self):
        # Windows'ta ("nt") ekranı "cls" ile, Mac/Linux'ta "clear" ile temizliyoruz
        # tek satırlık if-else (üçlü ifade) kullandım, böylece hangi sistemde çalışırsa çalışsın sorun çıkmaz
        os.system("cls" if os.name == "nt" else "clear")

    def not_ekle(self): #1 # başlık ve içerik ardından kaydetmek için enter
        KLASOR = "notlar"  # notların duracağı klasörün adı, büyük harf yazdım çünkü değişmeyecek bir değer
        os.makedirs(KLASOR, exist_ok=True)  # klasör yoksa oluşturur, varsa dokunmaz
        # önce notun adını soruyoruz, bu ad aynı zamanda dosyanın adı olacak
        not_adi = input("Not Adı Giriniz: ")
        print("Not Adı Kaydedildi!")
        time.sleep(1.5)  # kullanıcı mesajı görsün diye azıcık bekle
        self.temizle()  # ekranı temizle ki ortalık dağılmasın
        
        # şimdi de notun kendisini alıyoruz (şu an sadece tek satır alıyor, Enter'a basınca bitiyor)
        not_icerigi = input("Notunuzu Yazınız(bitirmek için ENTER): ")
        # klasör + not adı + .txt'yi birleştirip dosyanın tam yolunu çıkarıyoruz
        # os.path.join kullandım ki / ya da \ derdi yaşamayalım
        yol = os.path.join(KLASOR, not_adi + ".txt")
        # aynı isimde not varsa üstüne yazıp eskisini ezmeyelim diye kontrol ediyoruz
        if os.path.exists(yol):
            print("Bu isimde not zaten var!")
            return  # fonksiyondan çık, ana menüye dön (not: burada ekran temizlenmiyor, mesaj ekranda kalıyor)
        # "w" yazma modu, utf-8 de Türkçe karakterler (ş, ğ, ı...) bozulmasın diye
        # with kullanınca iş bitince dosya kendiliğinden kapanıyor, close() yazmama gerek yok
        with open(yol, "w", encoding="utf-8") as f:
            f.write(not_icerigi)  # notu dosyanın içine yaz
            print("Not kaydedildi!")
        time.sleep(1.5)
        self.temizle()
        
        print("Not Kaydedildi!, Ana Menüye Dönülüyor...")  # (evet iki kere "kaydedildi" diyor, sonra sadeleştiririm)
        time.sleep(1.5)
        self.temizle()
        
    def not_listele(self):
        KLASOR = "notlar" #2 # kaydedilen notları listeleyecek
        # klasörün içindeki bütün dosyaları tek tek dolaşıyoruz
        # (dikkat: hiç not eklenmemişse "notlar" klasörü yoktur ve burada hata verir)
        for dosya in os.listdir(KLASOR):
            # sadece .txt olanları al, başka bir dosya atılmışsa karışmasın
            if dosya.endswith(".txt"):
                # dosya[:-4] sondaki ".txt" kısmını kesip atıyor, geriye sadece not adı kalıyor
                print(f"-{dosya[:-4]} Adlı Not.")
        time.sleep(1.5)
        # liste ekrandan hemen silinmesin diye kullanıcı ENTER'a basana kadar bekliyoruz
        input("Ana Menüye Dönmek İçin ENTER Tuşuna Basınız.")
        self.temizle()
            
    def not_oku(self): #3 # okumak istediği notu seçecek ardından o not dosyası açılacak
        KLASOR = "notlar" 
        # strip() baştaki ve sondaki boşlukları siliyor, yanlışlıkla boşluk basılırsa not bulunamaz olmasın
        ad = input("Hangi not(ana menü için q): ").strip()
        # q yazdıysa hiçbir şey okumadan ana menüye dön
        if ad == "q":
            print("Ana Menüye Dönülüyor.")
            time.sleep(1.5)
            self.temizle()
            return
        else:
            # yazılan ada göre dosyanın yolunu hazırla
            yol = os.path.join(KLASOR, ad + ".txt")
            time.sleep(1.5)
            self.temizle()
            # böyle bir dosya gerçekten var mı diye bakıyoruz
            if os.path.exists(yol):
                self.temizle()
                print("Not Okunuyor...")
                time.sleep(1.5)
                self.temizle()
                # "r" okuma modu, yine utf-8 ki Türkçe karakterler düzgün görünsün
                with open(yol, "r", encoding="utf-8") as f:
                    # \n yeni satır demek, başlığı ve notu alt alta güzel göstermek için kullandım
                    print(f"NOT ADI\n{ad}\n\nNOT\n{f.read()}")
                    time.sleep(1.5)
                    input("Ana Menüye Dönmek İçin ENTER Tuşuna Basınız.")
                    self.temizle()
            else:
                # not yoksa uyar, sonra fonksiyon kendi kendini tekrar çağırıp yeniden sorsun
                # (buna recursion yani özyineleme deniyor, kendi kendini çağıran fonksiyon)
                print("Böyle bir not yok.") 
                time.sleep(1.5)
                self.temizle()
                return self.not_oku()

    def not_sil(self): #4 # istediği notu silebilecek
        KLASOR = "notlar"  # notların durduğu klasör
        # strip() ile baştaki/sondaki boşlukları atıyoruz, yanlışlıkla boşluk basılırsa not bulunamaz olmasın
        ad = input("Silinecek not(çıkmak için q): ").strip()
        # q yazdıysa hiçbir şey silmeden ana menüye dönüyoruz
        if ad == "q":
            print("Ana Menüye Dönülüyor.")
            time.sleep(1.5)
            self.temizle()
            return  # fonksiyondan çık, aşağıdaki silme kısmına hiç inme

        # q değilse buraya geliyoruz, silinecek dosyanın yolunu burada hazırlıyoruz
        # (eskiden bu satır q bloğunun içindeydi, o yüzden silme çalışmıyordu)
        yol = os.path.join(KLASOR, ad + ".txt")
        # not dosyası yoksa uyar ve tekrar sor
        if not os.path.exists(yol):
            time.sleep(1.5)
            print("Böyle bir not yok.")
            time.sleep(1.5)
            self.temizle()
            return self.not_sil()  # kendini tekrar çağırıp yeniden soruyor (recursion)
        else:
            time.sleep(1.5)
            # yanlışlıkla silinmesin diye önce onay soruyoruz, e = evet, h = hayır
            # lower() ile büyük "E" yazılsa da kabul ediyor
            onay = input(f"'{ad}' silinsin mi? (e/h): ").strip().lower()
            if onay == "e":
                os.remove(yol)  # dosyayı kalıcı olarak siler, çöp kutusu falan yok, geri dönüşü yok
                time.sleep(1.5)
                print("Not silindi.")
                time.sleep(1.5)
            else:
                # e dışında ne yazılırsa yazılsın silmiyoruz, güvenli taraftan gidiyoruz
                time.sleep(1.5)
                print("Silme iptal edildi.")
        time.sleep(1.5)
        # sonuç ekranda hemen kaybolmasın diye ENTER'a basana kadar bekle
        input("Ana Menüye Dönmek İçin ENTER Tuşuna Basınız.")
        self.temizle()

    def ana_menu(self):
        # program kapanana kadar menüyü sürekli göstermek için sonsuz döngü
        while True:
            print("1-Not Ekle\n2-Notları Listele\n3-Not Oku\n4-Not Sil\n5-Çıkış")
            # seçimi sayıya çeviriyoruz (not: harf yazılırsa program hata verip kapanır)
            secim = int(input("Seçiminiz: "))

            # hangi sayı girildiyse ona uygun metodu çağırıyoruz
            if secim == 1:
                self.temizle()
                print("Not Ekle Seçildi, Not Ekleme Menüsü Açılıyor...")
                time.sleep(1.5)
                self.temizle()
                self.not_ekle()
                            
            elif secim == 2:
                self.temizle()
                print("Notları Listele Seçildi, Not Listesi Açılıyor...")
                time.sleep(1.5)
                self.temizle()
                self.not_listele()
                
                    
            elif secim == 3:
                self.temizle()
                print("Not Oku Seçildi, Not Okuma Menüsü Açılıyor...")
                time.sleep(1.5)
                self.temizle()
                self.not_oku()

            elif secim == 4:
                self.temizle()
                print("Not Sil Seçildi, Not Silme Menüsü Açılıyor...")
                time.sleep(1.5)
                self.temizle()
                self.not_sil()
                                
            elif secim == 5: #5
                print("Çıkış Seçildi, Çıkış Yapılıyor...")
                time.sleep(1.5)
                break  # döngüyü kır, böylece program biter

            else:
                # 1-5 dışında bir sayı girildiyse buraya düşüyor
                print("Geçerli bir seçim yapınız.")
                time.sleep(1.5)
                # (burada self.temizle() yerine dışarıdaki not_defteri nesnesini kullanmışım, çalışıyor ama self daha doğru olurdu)
                not_defteri.temizle()

# start
# sınıftan bir nesne üretiyoruz, artık not_defteri üzerinden metotlara ulaşabiliriz
not_defteri = Not_Defteri()

# programı başlat, menü açılıyor
not_defteri.ana_menu()