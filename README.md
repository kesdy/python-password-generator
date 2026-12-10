<div align="center">

# 🔐 Python Password Generator

**Secure, customizable password generator with a GUI · Arayüzlü, güvenli ve özelleştirilebilir parola oluşturucu**

[🇬🇧 English](#-english) · [🇹🇷 Türkçe](#-türkçe)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-Apache%202.0-green) ![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20TR-orange)

</div>

---

## 🇬🇧 English

### Features
- 🖥️ Simple desktop **GUI** (Tkinter, no extra install) + terminal mode (`--cli`)
- 🔒 Cryptographically secure randomness (`secrets` module)
- ✅ Guarantees at least one character of every selected type
- 🎚️ Length slider (4–128), generate up to 20 passwords at once
- 🔤 Lowercase / uppercase / numbers / symbols, option to exclude look-alike characters (`O 0 l 1 I`)
- 📊 Live strength meter with entropy (bits)
- 📋 One-click copy, show/hide, password history (double-click to copy)
- 🌍 Language switching (English + Türkçe) from JSON files – add a language by adding one file

### Setup
1. Install [Python 3.8+](https://www.python.org/downloads/). *(Linux: `sudo apt install python3-tk` if Tkinter is missing.)*
2. Download or clone the project:
   ```bash
   git clone https://github.com/kesdy/python-password-generator.git
   cd python-password-generator
   ```
3. Run it – no dependencies needed:
   ```bash
   python app.py            # GUI
   python app.py --cli      # terminal mode
   python app.py --lang tr  # start in Turkish
   ```

### Project structure
```
app.py            entry point
passgen/core.py   password logic
passgen/gui.py    Tkinter interface
passgen/cli.py    terminal version
passgen/i18n.py   JSON translation loader
locales/          en.json, tr.json
```

### Adding a new language
Copy `locales/en.json` to e.g. `locales/de.json`, change `"_name"` and translate the values. It appears in the language menu automatically.

### FAQ
**Is it safe?** Passwords are generated locally with Python's `secrets` module and are never sent anywhere or saved to disk.

**Why is there no `pip install`?** The project only uses the standard library.

**Tkinter is missing.** Install it (`python3-tk` on Debian/Ubuntu) or use `python app.py --cli`; the app falls back to terminal mode automatically.

**How long should my password be?** 16+ characters with all types is a good default.

---

## 🇹🇷 Türkçe

### Özellikler
- 🖥️ Basit masaüstü **arayüzü** (Tkinter, ek kurulum yok) + terminal modu (`--cli`)
- 🔒 Kriptografik olarak güvenli rastgelelik (`secrets` modülü)
- ✅ Seçilen her karakter türünden en az bir karakter garantisi
- 🎚️ Uzunluk kaydırıcısı (4–128), tek seferde 20 parolaya kadar oluşturma
- 🔤 Küçük harf / büyük harf / rakam / sembol, benzer karakterleri çıkarma seçeneği (`O 0 l 1 I`)
- 📊 Entropi (bit) ile canlı güç göstergesi
- 📋 Tek tıkla kopyalama, göster/gizle, parola geçmişi (çift tıkla kopyala)
- 🌍 JSON dosyalarıyla dil değiştirme (English + Türkçe) – yeni dil için tek dosya eklemek yeterli

### Kurulum
1. [Python 3.8+](https://www.python.org/downloads/) kurun. *(Linux: Tkinter yoksa `sudo apt install python3-tk`.)*
2. Projeyi indirin veya klonlayın:
   ```bash
   git clone https://github.com/kesdy/python-password-generator.git
   cd python-password-generator
   ```
3. Çalıştırın – bağımlılık gerekmez:
   ```bash
   python app.py            # Arayüz
   python app.py --cli      # terminal modu
   python app.py --lang tr  # Türkçe başlat
   ```

### Proje yapısı
```
app.py            giriş noktası
passgen/core.py   parola mantığı
passgen/gui.py    Tkinter arayüzü
passgen/cli.py    terminal sürümü
passgen/i18n.py   JSON çeviri yükleyici
locales/          en.json, tr.json
```

### Yeni dil ekleme
`locales/en.json` dosyasını `locales/de.json` gibi kopyalayın, `"_name"` değerini ve metinleri çevirin. Dil menüsünde otomatik görünür.

### SSS
**Güvenli mi?** Parolalar Python'un `secrets` modülüyle yerelde oluşturulur; hiçbir yere gönderilmez ve diske kaydedilmez.

**Neden `pip install` yok?** Proje yalnızca standart kütüphaneyi kullanır.

**Tkinter bulunamadı.** Kurun (Debian/Ubuntu'da `python3-tk`) veya `python app.py --cli` kullanın; uygulama otomatik olarak terminal moduna geçer.

**Parola ne kadar uzun olmalı?** Tüm türlerle 16+ karakter iyi bir başlangıçtır.

---

## 📄 License · Lisans

Apache License 2.0 – see [LICENSE](LICENSE). / Apache Lisansı 2.0 – [LICENSE](LICENSE) dosyasına bakın.

Made by **kesdy** & AkicaJS · © 2024
