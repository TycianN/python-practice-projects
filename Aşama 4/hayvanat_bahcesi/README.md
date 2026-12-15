# Hayvanat Bahçesi 

## Ne yapıyor?
Konsolda çalışan, menülü bir hayvanat bahçesi programı. Kullanıcı bir hayvan seçiyor (Mamut veya Kedi), sonra o hayvanla bir eylem yapıyor: türünü ve adını öğrenme, sesini duyma ya da saldırtma.

`Hayvan` ana sınıfından türeyen alt sınıflar `ses_cikar()` ve `saldir()` metotlarını kendi şekillerinde yazıyor. Örneğin Mamut'un sesi "yer sarsılıyor" diye çıkarken Kedi sadece miyavlıyor. Saldırıda da Mamut "Saldırır!", Kedi "Saldırmaya Çalışır!" yazdırıyor.

## Kullanılan konular
- **Kalıtım:** `Mamut` ve `Kedi`, `Hayvan` sınıfından türüyor ve `super().__init__` ile ortak özellikleri (tür, ad, yaş) kullanıyor.
- **Polimorfizm:** `ses_cikar()` ve `saldir()` alt sınıflarda ezilerek (override) farklı davranıyor. Hayvanlar tek bir listede tutuluyor ve menüde aynı satırla çağrılıyor, hangi hayvan seçildiyse onun versiyonu çalışıyor.
- **Hata yönetimi:** `try/except` ile sayı yerine harf girilince program çökmüyor.

## Nasıl çalıştırılır?
```
python hayvanat_bahcesi.py
```
Menüden hayvanı seç, sonra yapmak istediğin eylemi seç. Çıkmak için `0` yaz.

## Notlarım
- Polimorfizmi, hayvanları tek listede tutup aynı metodu çağırarak denedim.
- Yeni bir hayvan eklemek için sadece yeni bir sınıf yazıp listeye eklemek yeterli, menüye dokunmak gerekmiyor.
