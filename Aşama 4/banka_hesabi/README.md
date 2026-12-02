# TyciannBank

## 🇬🇧 English

### What does it do?
A simple command-line bank account simulation written in Python. A user signs up with a name, surname and a 4-digit PIN, then logs in with the PIN (3 attempts). After logging in, the user can deposit money and view the account details. Every transaction is saved with its date, and the history is shown grouped by day in a table. Withdrawing is still in progress.

### Features
- Sign up (name, surname, 4-digit PIN) and PIN login with 3 attempts
- Deposit with input validation (letters, zero, negative, `nan` and `inf` are rejected)
- Account details: holder, balance and transaction history grouped by date
- Colored, bank-style terminal interface (colorama)
- Withdraw: in progress

### Concepts used
class, `json`, `pathlib`, `datetime`, `try/except`, f-string formatting, `colorama`

### Requirements
- Python 3
- colorama

### How to run
```
pip install colorama
python main.py
```
(Use your own file name instead of `main.py`.)

### Data
Data is stored in the `TyciannBank` folder inside the user's home directory, so it works on every PC:
- `user_details.json`: name, surname, PIN and balance
- `transaction_history.json`: list of transactions (type, amount, balance after, date)

### Notes
- The withdraw menu is a placeholder for now.
- The PIN is stored as plain text, so this project is for learning only and not for real use.

---

## 🇹🇷 Türkçe

### Ne yapıyor?
Python ile yazılmış, komut satırında çalışan basit bir banka hesabı simülasyonu. Kullanıcı ad, soyad ve 4 haneli PIN ile kayıt olur, sonra PIN ile giriş yapar (3 deneme hakkı). Giriş yaptıktan sonra para yatırabilir ve hesap detaylarını görebilir. Her işlem tarihiyle kaydedilir, geçmiş tabloda günlere göre gruplanarak gösterilir. Para çekme kısmı henüz yapım aşamasında.

### Özellikler
- Kayıt olma (ad, soyad, 4 haneli PIN) ve 3 denemeli PIN ile giriş
- Girdi kontrollü para yatırma (harf, sıfır, negatif, `nan` ve `inf` reddedilir)
- Hesap detayları: hesap sahibi, bakiye ve tarihe göre gruplanmış işlem geçmişi
- Renkli, banka tarzı terminal arayüzü (colorama)
- Para çekme: yapım aşamasında

### Kullanılan konular
sınıf (class), `json`, `pathlib`, `datetime`, `try/except`, f-string biçimlendirme, `colorama`

### Gereksinimler
- Python 3
- colorama

### Nasıl çalıştırılır?
```
pip install colorama
python main.py
```
(`main.py` yerine kendi dosya adını yaz.)

### Veriler
Veriler kullanıcının ana dizinindeki `TyciannBank` klasöründe tutulur, böylece her bilgisayarda çalışır:
- `user_details.json`: ad, soyad, PIN ve bakiye
- `transaction_history.json`: işlem listesi (tür, miktar, işlem sonrası bakiye, tarih)

### Notlarım
- Para çekme menüsü şimdilik sadece yer tutucu.
- PIN düz metin olarak saklanıyor, bu yüzden proje sadece öğrenme amaçlı, gerçek kullanıma uygun değil.