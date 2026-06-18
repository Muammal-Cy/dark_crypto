# ☠️ DarkCrypto Suite v2.0

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Kali Linux](https://img.shields.io/badge/Kali_Linux-Supported-blueviolet?style=for-the-badge&logo=kalilinux)
![Flask](https://img.shields.io/badge/Flask-Web_UI-black?style=for-the-badge&logo=flask)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen?style=for-the-badge)

**Advanced Encryption & Offensive Security Toolkit**  
*Built for Penetration Testers, Security Researchers, and Cyber Defense Teams.*

</div>

---

## 📖 Overview

**DarkCrypto Suite** is a powerful, multi-purpose cryptographic toolkit designed specifically for **Kali Linux** and offensive security operations. It combines classic cryptography (Caesar, Zigzag, Hill) with modern military-grade algorithms (AES-256, RSA) and built-in cryptanalysis tools (Bruteforce, Frequency Analysis).

Unlike standard encryption tools, DarkCrypto provides **dual interfaces**:
- **CLI (Command Line Interface)**: For speed, automation, and script integration.
- **Web UI (Flask Server)**: For visual experimentation and team collaboration.

> **⚠️ Disclaimer:** This tool is intended for **authorized security testing, educational purposes, and CTF competitions only**. The author is not responsible for any illegal use.

---

## 🚀 Features

### 🔐 Encryption Algorithms
| Algorithm | Type | Key Size | Description |
| :--- | :--- | :--- | :--- |
| **Caesar** | Symmetric (Substitution) | 1-25 | Classic shift cipher with bruteforce attack support. |
| **Zigzag** | Symmetric (Transposition) | Variable | Rail Fence cipher for pattern-based encryption. |
| **Hill** | Symmetric (Polygraphic) | 9 chars (3x3) | Matrix-based encryption with modular arithmetic. |
| **AES-256** | Symmetric (Block) | 16/24/32 bytes | Industry-standard encryption (CBC mode). |
| **RSA** | Asymmetric | 2048/4096 bits | Public-key cryptography with digital signature support. |

### ⚔️ Offensive & Attack Tools
- **Bruteforce Engine**: Cracks Caesar ciphers in milliseconds (all 26 shifts).
- **Frequency Analysis**: Statistical cryptanalysis to break substitution ciphers.
- **Key Generator**: Auto-generates RSA key pairs (`public_key.pem`, `private_key.pem`).

### 💻 Interfaces
- **CLI**: Full control with `argparse` flags for automation.
- **Web UI**: Sleek dark-themed interface with real-time encryption/decryption.

### 🛡️ Additional Features
- **Stealth Mode**: Suppresses all console outputs for covert operations.
- **Logging System**: Tracks all activities and errors for audit trails.
- **File Support**: Encrypt/Decrypt text files directly.

---

## 📦 Installation (Kali Linux)

### 1. Clone the Repository
```bash
git clone https://github.com/Muammal-Cy/dark_crypto.git
cd dark_crypto

2. Setup Virtual Environment (Recommended)
Kali Linux enforces external package management. Use venv to isolate dependencies:

bash
python3 -m venv dark_env
source dark_env/bin/activate

3. Install Dependencies
bash
pip install -r requirements.txt
Note: requirements.txt includes flask, pycryptodome, and numpy.


4. Run the Web Interface (Optional)
bash
cd web
python app.py
Now open your browser and navigate to: http://127.0.0.1:5000

🎯 Usage Guide
🔹 Command-Line Interface (CLI)
General Syntax:

bash
python main.py -a [algorithm] -m [mode] -t [text] -k [key]
Examples:
Caesar Cipher (Encrypt/Decrypt):

bash
python main.py -a caesar -m encrypt -t "HELLO" -k 3
# Output: KHOOR

python main.py -a caesar -m decrypt -t "KHOOR" -k 3
# Output: HELLO
Bruteforce Attack (Crack Caesar):

bash
python main.py -a caesar -t "KHOOR" --bruteforce
# Displays all 26 shifts instantly.
AES-256 Encryption:

bash
python main.py -a aes -m encrypt -t "SECRET" -k "1234567890123456"
RSA Key Generation & Encryption:

bash
# Generate keys
python main.py -a rsa --generate-keys

# Encrypt using public key
python main.py -a rsa -m encrypt -t "HELLO" -k "public_key.pem"

# Decrypt using private key
python main.py -a rsa -m decrypt -t "[encrypted_text]" -k "private_key.pem"
Frequency Analysis:

bash
python main.py -a caesar -t "KHOOR" --frequency


Web Interface (Flask UI)
Start the server:

bash
cd web && python app.py
Open http://127.0.0.1:5000 in your browser.

Select an algorithm, enter your text and key, then click:

Encrypt 🔒

Decrypt 🔓

Bruteforce 💥

Frequency Analysis 📊

Generate RSA Keys 🔑

The Web UI is fully responsive and features a cyberpunk-styled dark theme.




📞 Contact
GitHub: github.com/Muammal-Cy/

LinkedIn: www.linkedin.com/in/moamal-falah-890b98260

<div align="center"> Made with ☠️ by Muammal-cy </div> ```
