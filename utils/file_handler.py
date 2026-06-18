"""
File Handler Module
Reading and writing files (text and binary)
"""

import os

class FileHandler:
    @staticmethod
    def read(file_path):
        """Read text from a file"""
        try:
            if not os.path.exists(file_path):
                print(f"[!] Error: File '{file_path}' not found")
                return None
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"[!] Error reading file: {e}")
            return None
    
    @staticmethod
    def write(file_path, data):
        """Write text to a file"""
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(data)
            print(f"[+] Data written to {file_path}")
            return True
        except Exception as e:
            print(f"[!] Error writing file: {e}")
            return False
    
    @staticmethod
    def read_binary(file_path):
        """Read binary data from a file (for images, executables)"""
        try:
            if not os.path.exists(file_path):
                print(f"[!] Error: File '{file_path}' not found")
                return None
            with open(file_path, 'rb') as f:
                return f.read()
        except Exception as e:
            print(f"[!] Error reading binary file: {e}")
            return None
    
    @staticmethod
    def write_binary(file_path, data):
        """Write binary data to a file"""
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'wb') as f:
                f.write(data)
            print(f"[+] Binary data written to {file_path}")
            return True
        except Exception as e:
            print(f"[!] Error writing binary file: {e}")
            return False
