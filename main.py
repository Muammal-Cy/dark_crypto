#!/usr/bin/env python3
"""
DarkCrypto Suite v2.0
Advanced Encryption & Offensive Security Tool
"""

import argparse
import sys
from modules.caesar import Caesar
from modules.zigzag import Zigzag
from modules.hill import Hill
from modules.aes import AES
from modules.rsa import RSA
from attacks.bruteforce import Bruteforce
from attacks.frequency import Frequency
from utils.file_handler import FileHandler

BANNER = """
██████╗  █████╗ ██████╗ ██╗  ██╗
██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
██║  ██║███████║██████╔╝█████╔╝ 
██║  ██║██╔══██║██╔══██╗██╔═██╗ 
██████╔╝██║  ██║██║  ██║██║  ██╗
╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
    DarkCrypto Suite v2.0
"""

def main():
    print(BANNER)
    
    parser = argparse.ArgumentParser(description="DarkCrypto Suite")
    parser.add_argument("-a", "--algorithm", choices=['caesar', 'zigzag', 'hill', 'aes', 'rsa'], required=True)
    parser.add_argument("-m", "--mode", choices=['encrypt', 'decrypt'], required=True)
    parser.add_argument("-t", "--text", help="Input text")
    parser.add_argument("-k", "--key", help="Encryption key")
    parser.add_argument("-f", "--file", help="Input file path")
    parser.add_argument("--bruteforce", action="store_true", help="Bruteforce Caesar")
    parser.add_argument("--frequency", action="store_true", help="Frequency analysis")
    
    args = parser.parse_args()
    
    # قراءة النص
    text = args.text
    if args.file:
        text = FileHandler.read(args.file)
    
    # تنفيذ الخوارزمية
    if args.algorithm == 'caesar':
        cipher = Caesar()
        if args.bruteforce:
            Bruteforce.caesar(text)
        elif args.frequency:
            Frequency.analyze(text)
        elif args.mode == 'encrypt':
            result = cipher.encrypt(text, int(args.key))
            print(f"[+] Encrypted: {result}")
        else:
            result = cipher.decrypt(text, int(args.key))
            print(f"[+] Decrypted: {result}")
    
    elif args.algorithm == 'zigzag':
        cipher = Zigzag()
        if args.mode == 'encrypt':
            result = cipher.encrypt(text)
        else:
            result = cipher.decrypt(text)
        print(f"[+] Result: {result}")
    
    elif args.algorithm == 'hill':
        cipher = Hill()
        if args.mode == 'encrypt':
            result = cipher.encrypt(text, args.key)
        else:
            result = cipher.decrypt(text, args.key)
        print(f"[+] Result: {result}")
    
    elif args.algorithm == 'aes':
        cipher = AES()
        if args.mode == 'encrypt':
            result = cipher.encrypt(text, args.key)
        else:
            result = cipher.decrypt(text, args.key)
        print(f"[+] Result: {result}")
    
    elif args.algorithm == 'rsa':
        cipher = RSA()
        if args.mode == 'encrypt':
            result = cipher.encrypt(text, args.key)
        else:
            result = cipher.decrypt(text, args.key)
        print(f"[+] Result: {result}")

if __name__ == "__main__":
    main()
