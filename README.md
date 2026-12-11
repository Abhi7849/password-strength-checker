# 🔐 Password Strength Checker

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![No Storage](https://img.shields.io/badge/Privacy-Never%20Stored-brightgreen)

A small Python CLI that checks how strong a password is — **100% locally**.
Your password is never stored, logged, or sent anywhere.

## ✨ Features
- Strength score **0–100** with a visual bar
- Label: Weak / Fair / Good / Strong / Excellent
- Entropy estimate in bits
- Practical tips to make it stronger
- Detects common passwords, sequences (`123`, `abc`, `qwerty`) and repeats
- Hidden input prompt (recommended) so the password does not show on screen

## 🚀 Run
```bash
python3 password_strength.py
# Enter password (hidden):
```
Or pass it directly (less private, shows in shell history):
```bash
python3 password_strength.py 'Tr7!kQ9#mZ2$xL8p'
```

## 📺 Sample Output
```
Strength: Excellent  (90/100)
[##################--]
Entropy:  111.4 bits
Tips:
  - Great password. Use a unique one for every account.
```
```
Strength: Weak  (10/100)
[##------------------]
Entropy:  37.6 bits
Tips:
  - Longer is stronger - aim for 12+ characters.
  - Add uppercase letters.
  - Add numbers.
  - Add symbols like ! @ # $.
  - This is a very common password - never use it.
```

## 🧪 Tests
```bash
python3 -m pytest tests -q
```

## 💡 Try This
- Check your own password ideas (never share them with anyone).
- Extension idea: add a passphrase generator, or check against a bigger common-password list.

## 📄 Licence
MIT — free to use and modify.

Built by [Abhishek Pradhan G](https://github.com/Abhi7849) 🇮🇳
