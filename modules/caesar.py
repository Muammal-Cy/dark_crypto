class Caesar:
    @staticmethod
    def encrypt(text, shift):
        result = []
        for char in text:
            if char.isupper():
                result.append(chr((ord(char) + shift - 65) % 26 + 65))
            elif char.islower():
                result.append(chr((ord(char) + shift - 97) % 26 + 97))
            else:
                result.append(char)
        return ''.join(result)
    
    @staticmethod
    def decrypt(text, shift):
        return Caesar.encrypt(text, -shift)
