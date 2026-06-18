from Crypto.Cipher import AES as AESLib
from Crypto.Util.Padding import pad, unpad
import base64

class AES:
    @staticmethod
    def encrypt(text, key):
        key = key.encode('utf-8')
        cipher = AESLib.new(key, AESLib.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(text.encode('utf-8'), AESLib.block_size))
        iv = base64.b64encode(cipher.iv).decode('utf-8')
        ct = base64.b64encode(ct_bytes).decode('utf-8')
        return f"{iv}:{ct}"
    
    @staticmethod
    def decrypt(text, key):
        iv, ct = text.split(':')
        key = key.encode('utf-8')
        iv = base64.b64decode(iv)
        ct = base64.b64decode(ct)
        cipher = AESLib.new(key, AESLib.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AESLib.block_size)
        return pt.decode('utf-8')
