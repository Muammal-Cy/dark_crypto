"""
RSA Cryptosystem Module - CORRECTED VERSION
Fixed Modular Inverse using Extended Euclidean Algorithm
"""

import random
from Crypto.Util import number

class RSA:
    def __init__(self, key_size=2048):
        self.key_size = key_size
        self.public_key = None
        self.private_key = None
        self.n = None
        self.e = None
        self.d = None
    
    def _gcd(self, a, b):
        while b != 0:
            a, b = b, a % b
        return a
    
    # ✅ الحل السحري: خوارزمية إقليدس الموسعة (بدون حلقات تكرارية ضخمة)
    def _mod_inverse(self, a, m):
        """
        حساب المعكوس الضربي باستخدام Extended Euclidean Algorithm
        هذه هي الطريقة الصحيحة التي تعمل في أجزاء من الثانية بدلاً من سنوات
        """
        a = a % m
        m0 = m
        y = 0
        x = 1
        
        if m == 1:
            return 0
        
        while a > 1:
            q = a // m
            t = m
            
            m = a % m
            a = t
            t = y
            
            y = x - q * y
            x = t
        
        if x < 0:
            x = x + m0
        
        return x
    
    def _generate_prime(self, bits):
        """توليد عدد أولي بحجم معين"""
        return number.getPrime(bits)
    
    def generate_keys(self):
        """توليد مفاتيح RSA"""
        print("[+] Generating RSA keys (this takes a few seconds)...")
        
        # اختيار عددين أوليين
        p = self._generate_prime(self.key_size // 2)
        q = self._generate_prime(self.key_size // 2)
        while p == q:
            q = self._generate_prime(self.key_size // 2)
        
        # حساب n = p * q
        self.n = p * q
        
        # حساب phi = (p-1) * (q-1)
        phi = (p - 1) * (q - 1)
        
        # اختيار الأس العام e (65537 هو المعيار الذهبي)
        self.e = 65537
        while self._gcd(self.e, phi) != 1:
            self.e = random.randrange(2, phi)
        
        # ✅ هنا يتم حساب المعكوس بسرعة البرق باستخدام الخوارزمية الجديدة
        self.d = self._mod_inverse(self.e, phi)
        
        self.public_key = (self.n, self.e)
        self.private_key = (self.n, self.d)
        
        print("[+] RSA Keys generated successfully!")
        return self.public_key, self.private_key
    
    def encrypt(self, plaintext, public_key=None):
        if public_key is None:
            public_key = self.public_key
        n, e = public_key
        
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        block_size = (n.bit_length() - 1) // 8
        blocks = []
        for i in range(0, len(plaintext), block_size):
            block = int.from_bytes(plaintext[i:i+block_size], 'big')
            blocks.append(block)
        
        encrypted_blocks = []
        for block in blocks:
            if block >= n:
                raise ValueError("Plaintext block too large")
            encrypted_blocks.append(pow(block, e, n))
        
        result = b''
        for block in encrypted_blocks:
            result += block.to_bytes((n.bit_length() + 7) // 8, 'big')
        
        return result.hex()
    
    def decrypt(self, ciphertext, private_key=None):
        if private_key is None:
            private_key = self.private_key
        n, d = private_key
        
        if isinstance(ciphertext, str):
            ciphertext = bytes.fromhex(ciphertext)
        
        block_size = (n.bit_length() + 7) // 8
        blocks = []
        for i in range(0, len(ciphertext), block_size):
            block = int.from_bytes(ciphertext[i:i+block_size], 'big')
            blocks.append(block)
        
        decrypted_blocks = []
        for block in blocks:
            decrypted_blocks.append(pow(block, d, n))
        
        result = b''
        for block in decrypted_blocks:
            block_bytes = block.to_bytes((n.bit_length() - 1) // 8, 'big')
            result += block_bytes
        
        result = result.lstrip(b'\x00')
        return result.decode('utf-8')
    
    def save_keys(self, public_file='public_key.pem', private_file='private_key.pem'):
        from Crypto.PublicKey import RSA as RSAKey
        key = RSAKey.construct((self.n, self.e, self.d))
        with open(private_file, 'wb') as f:
            f.write(key.export_key('PEM'))
        pub_key = RSAKey.construct((self.n, self.e))
        with open(public_file, 'wb') as f:
            f.write(pub_key.export_key('PEM'))
        print(f"[+] Keys saved to {public_file} and {private_file}")
