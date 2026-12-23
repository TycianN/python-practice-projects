# Kütüphane Yönetim Sistemi

## Ne yapıyor?
Kitapların ve üyelerin takip edildiği basit bir Python programı. Kitap ekleme, üye ekleme, ödünç verme, iade alma ve kimde hangi kitap olduğunu listeleme işlemlerini yapar.

## Sınıflar
- **Kitap:** Adını, yazarını ve kimin ödünç aldığını tutar.
- **Uye:** Üyenin adını ve elindeki kitapları tutar.
- **Kutuphane:** Kitapları ve üyeleri yönetir (`kitap_ekle`, `uye_ekle`, `odunc_ver`, `iade_al`, `listele`).

## Kullanılan konular
Birden fazla sınıfın birlikte çalışması, `__str__`, listeler

## Notlarım
- Bir nesneyi direkt yazdırınca adı değil adresi çıkıyor, `.ad` ya da `__str__` gerekiyor.
- İade alırken önce kitabı üyenin listesinden çıkarmak, sonra `odunc_alan`'ı `None` yapmak gerekiyor.