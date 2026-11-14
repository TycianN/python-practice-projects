# Not Defteri (CLI)

## Ne yapıyor?
Terminalde menüyle not eklenir, listelenir ve okunur. Notlar `notlar` klasöründe her biri ayrı bir .txt dosyası olarak saklanır, program kapanıp açılınca notlar durur. Not silme menüsü de var ama şu an çalışmıyor (Notlarım kısmına bak).

## Kullanılan konular
class ve metotlar, os ve os.path (makedirs, listdir, remove, exists, join), time.sleep, with open, f-string, while döngüsü, if/elif/else, input/strip/lower, recursion (not_oku kendini tekrar çağırıyor)

## Notlarım
- Her notu ayrı .txt dosyası yapmak aklıma yattı, hem basit hem de notlar klasörüne bakınca hepsini görebiliyorum.
- Ekranı temizleyip araya bekleme koyunca program daha "gerçek uygulama" gibi hissettiriyor, ama biraz fazla bekletmiş olabilirim :)
- Not silme şu an çalışmıyor. `not_sil`'deki silme kodu `return`'den sonra kalmış, hiç çalışmıyor. Girintiyi düzeltince çalışacak.
- Hiç not eklemeden "Notları Listele"ye basarsam program hata veriyor çünkü `notlar` klasörü henüz yok.
- Menüde sayı yerine harf yazarsam program çöküyor, `int(input())` yüzünden. try/except ile çözeceğim.
- Not içeriği şu an tek satır, Enter'a basınca bitiyor. Çok satırlı not yazmayı sonra eklemek istiyorum.