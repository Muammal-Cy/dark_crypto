class Bruteforce:
    @staticmethod
    def caesar(ciphertext):
        print("[+] Bruteforcing Caesar cipher...")
        for shift in range(26):
            plaintext = ''
            for char in ciphertext:
                if char.isupper():
                    plaintext += chr((ord(char) - shift - 65) % 26 + 65)
                elif char.islower():
                    plaintext += chr((ord(char) - shift - 97) % 26 + 97)
                else:
                    plaintext += char
            print(f"Shift {shift:2d}: {plaintext}")
