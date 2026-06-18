"""
Hill Cipher Module
Supports 2x2, 3x3, and 4x4 matrices
"""

import numpy as np
import math

class Hill:
    def __init__(self):
        self.matrix_size = 3  # Default 3x3
        self.key_matrix = None
        self.key_inverse = None
    
    def _char_to_num(self, char):
        """Convert character to number (A=0, B=1, ..., Z=25)"""
        return ord(char.upper()) - 65
    
    def _num_to_char(self, num):
        """Convert number to character (0=A, 1=B, ..., 25=Z)"""
        return chr(num + 65)
    
    def _create_key_matrix(self, key, size):
        """Create key matrix from string key"""
        key = key.upper().replace(' ', '')
        if len(key) != size * size:
            raise ValueError(f"Key must be {size*size} characters for {size}x{size} matrix")
        
        matrix = []
        for i in range(size):
            row = []
            for j in range(size):
                row.append(self._char_to_num(key[i*size + j]))
            matrix.append(row)
        
        return np.array(matrix)
    
    def _mod_inverse(self, matrix, modulus=26):
        """Calculate modular inverse of a matrix"""
        # Calculate determinant
        det = int(round(np.linalg.det(matrix)))
        # Modular inverse of determinant
        det_mod = det % modulus
        # Find modular multiplicative inverse using extended Euclidean algorithm
        det_inv = self._mod_inv(det_mod, modulus)
        
        # Calculate adjugate matrix
        adjugate = np.round(det * np.linalg.inv(matrix)).astype(int)
        
        # Calculate inverse matrix
        inverse_matrix = (det_inv * adjugate) % modulus
        
        return inverse_matrix
    
    def _mod_inv(self, a, m):
        """Extended Euclidean algorithm for modular inverse"""
        a = a % m
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        raise ValueError(f"No modular inverse for {a} mod {m}")
    
    def _prepare_text(self, text, size):
        """Prepare text for encryption (padding, uppercase)"""
        text = text.upper().replace(' ', '').replace('\n', '')
        # Padding with 'X'
        while len(text) % size != 0:
            text += 'X'
        return text
    
    def encrypt(self, plaintext, key, size=3):
        """Encrypt using Hill cipher"""
        self.matrix_size = size
        self.key_matrix = self._create_key_matrix(key, size)
        
        # Check if matrix is invertible mod 26
        det = int(round(np.linalg.det(self.key_matrix))) % 26
        if math.gcd(det, 26) != 1:
            raise ValueError("Key matrix is not invertible mod 26. Choose another key.")
        
        plaintext = self._prepare_text(plaintext, size)
        n = len(plaintext)
        
        # Convert plaintext to numbers
        numbers = [self._char_to_num(char) for char in plaintext]
        
        # Reshape into matrix
        plaintext_matrix = np.array(numbers).reshape(-1, size)
        
        # Encrypt
        cipher_matrix = (plaintext_matrix @ self.key_matrix) % 26
        
        # Convert back to text
        ciphertext = ''
        for row in cipher_matrix:
            for num in row:
                ciphertext += self._num_to_char(int(num))
        
        return ciphertext
    
    def decrypt(self, ciphertext, key, size=3):
        """Decrypt using Hill cipher"""
        self.matrix_size = size
        self.key_matrix = self._create_key_matrix(key, size)
        self.key_inverse = self._mod_inverse(self.key_matrix)
        
        ciphertext = ciphertext.upper().replace(' ', '').replace('\n', '')
        
        # Convert ciphertext to numbers
        numbers = [self._char_to_num(char) for char in ciphertext]
        
        # Reshape into matrix
        cipher_matrix = np.array(numbers).reshape(-1, size)
        
        # Decrypt
        plaintext_matrix = (cipher_matrix @ self.key_inverse) % 26
        
        # Convert back to text
        plaintext = ''
        for row in plaintext_matrix:
            for num in row:
                plaintext += self._num_to_char(int(num))
        
        # Remove padding 'X'
        plaintext = plaintext.rstrip('X')
        
        return plaintext

# Advanced Hill Cipher with Auto-key Generation
class AdvancedHill(Hill):
    def generate_key(self, size=3):
        """Generate a random invertible key matrix"""
        import random
        while True:
            # Generate random key
            key_chars = [chr(random.randint(65, 90)) for _ in range(size*size)]
            key = ''.join(key_chars)
            try:
                # Test if invertible
                matrix = self._create_key_matrix(key, size)
                det = int(round(np.linalg.det(matrix))) % 26
                if math.gcd(det, 26) == 1:
                    return key
            except:
                continue
