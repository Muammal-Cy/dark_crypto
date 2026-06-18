#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
DarkCrypto Web Interface
Flask server for encryption/decryption attacks
"""

import sys
import os
import json

# إضافة المسار الرئيسي للمشروع لاستيراد الوحدات
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, render_template, jsonify

# استيراد خوارزميات التشفير
from modules.caesar import Caesar
from modules.zigzag import Zigzag
from modules.hill import Hill
from modules.aes import AES
from modules.rsa import RSA
from attacks.bruteforce import Bruteforce
from attacks.frequency import Frequency

app = Flask(__name__)

@app.route('/')
def index():
    """الصفحة الرئيسية"""
    return render_template('index.html')
    
def parse_rsa_key(key_input):
    """تحميل مفتاح RSA من ملف (PEM) أو من نص (n, e)"""
    import os
    import ast
    from Crypto.PublicKey import RSA as RSAKey
    
    # 1. محاولة كملف
    if os.path.exists(key_input):
        with open(key_input, 'r') as f:
            key_data = f.read()
        rsa_key = RSAKey.import_key(key_data)
        return (rsa_key.n, rsa_key.e)
    
    # 2. محاولة كنص (n, e)
    try:
        parsed = ast.literal_eval(key_input)
        if isinstance(parsed, tuple) and len(parsed) == 2:
            return parsed
    except:
        pass
    
    raise ValueError("المفتاح غير صالح. يجب أن يكون مسار ملف .pem أو زوج أرقام (n, e)")
    
    

@app.route('/api/encrypt', methods=['POST'])
def api_encrypt():
    """نقطة نهاية التشفير"""
    data = request.get_json()
    algorithm = data.get('algorithm')
    text = data.get('text')
    key = data.get('key')
    
    if not text:
        return jsonify({'error': 'النص مطلوب'}), 400
    
    try:
        if algorithm == 'caesar':
            cipher = Caesar()
            if not key:
                return jsonify({'error': 'المفتاح مطلوب لتشفير قيصر'}), 400
            result = cipher.encrypt(text, int(key))
        
        elif algorithm == 'zigzag':
            cipher = Zigzag()
            result = cipher.encrypt(text)
        
        elif algorithm == 'hill':
            cipher = Hill()
            if not key or len(key) != 9:
                return jsonify({'error': 'مفتاح Hill يجب أن يكون 9 أحرف (3x3)'}), 400
            result = cipher.encrypt(text, key)
        
        elif algorithm == 'aes':
            cipher = AES()
            if not key or len(key) < 16:
                return jsonify({'error': 'مفتاح AES يجب أن يكون 16, 24, أو 32 حرفاً'}), 400
            result = cipher.encrypt(text, key)
        
        elif algorithm == 'rsa':
            cipher = RSA()
            if not key:
                return jsonify({'error': 'مفتاح RSA العمومي مطلوب'}), 400
            try:
                public_key = parse_rsa_key(key)
                result = cipher.encrypt(text, public_key)
            except Exception as e:
                return jsonify({'error': f'خطأ في المفتاح: {str(e)}'}), 400
        
        else:
            return jsonify({'error': 'خوارزمية غير معروفة'}), 400
        
        return jsonify({'result': result, 'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/decrypt', methods=['POST'])
def api_decrypt():
    """نقطة نهاية فك التشفير"""
    data = request.get_json()
    algorithm = data.get('algorithm')
    text = data.get('text')
    key = data.get('key')
    
    if not text:
        return jsonify({'error': 'النص مطلوب'}), 400
    
    try:
        if algorithm == 'caesar':
            cipher = Caesar()
            if not key:
                return jsonify({'error': 'المفتاح مطلوب لفك تشفير قيصر'}), 400
            result = cipher.decrypt(text, int(key))
        
        elif algorithm == 'zigzag':
            cipher = Zigzag()
            result = cipher.decrypt(text)
        
        elif algorithm == 'hill':
            cipher = Hill()
            if not key or len(key) != 9:
                return jsonify({'error': 'مفتاح Hill يجب أن يكون 9 أحرف'}), 400
            result = cipher.decrypt(text, key)
        
        elif algorithm == 'aes':
            cipher = AES()
            if not key or len(key) < 16:
                return jsonify({'error': 'مفتاح AES مطلوب'}), 400
            result = cipher.decrypt(text, key)
        
        elif algorithm == 'rsa':
            cipher = RSA()
            if not key:
                return jsonify({'error': 'مفتاح RSA الخاص مطلوب'}), 400
            try:
                # ملاحظة: parse_rsa_key ستعمل مع المفتاح الخاص أيضاً
                private_key = parse_rsa_key(key)
                result = cipher.decrypt(text, private_key)
            except Exception as e:
                return jsonify({'error': f'خطأ في المفتاح: {str(e)}'}), 400
        
        else:
            return jsonify({'error': 'خوارزمية غير معروفة'}), 400
        
        return jsonify({'result': result, 'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
        
        

@app.route('/api/bruteforce', methods=['POST'])
def api_bruteforce():
    """نقطة نهاية هجوم القوة العمياء على Caesar"""
    data = request.get_json()
    text = data.get('text')
    
    if not text:
        return jsonify({'error': 'النص المشفر مطلوب'}), 400
    
    try:
        results = []
        for shift in range(26):
            plaintext = ''
            for char in text:
                if char.isupper():
                    plaintext += chr((ord(char) - shift - 65) % 26 + 65)
                elif char.islower():
                    plaintext += chr((ord(char) - shift - 97) % 26 + 97)
                else:
                    plaintext += char
            results.append({'shift': shift, 'text': plaintext})
        
        return jsonify({'results': results, 'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500



@app.route('/api/frequency', methods=['POST'])
def api_frequency():
    """نقطة نهاية تحليل التكرار"""
    data = request.get_json()
    text = data.get('text')
    
    if not text:
        return jsonify({'error': 'النص مطلوب'}), 400
    
    try:
        from collections import Counter
        clean = ''.join(c for c in text if c.isalpha()).upper()
        freq = Counter(clean)
        total = len(clean) if clean else 1
        
        results = []
        for char, count in freq.most_common():
            results.append({
                'char': char,
                'count': count,
                'percentage': round((count / total) * 100, 2)
            })
        
        return jsonify({'results': results, 'success': True})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500



@app.route('/api/generate_rsa', methods=['POST'])
def api_generate_rsa():
    """توليد مفاتيح RSA"""
    try:
        rsa = RSA()
        keys = rsa.generate_keys()
        public_key = keys[0]
        private_key = keys[1]
        
        return jsonify({
            'public_key': f"({public_key[0]}, {public_key[1]})",
            'private_key': f"({private_key[0]}, {private_key[1]})",
            'success': True
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
        
        

if __name__ == '__main__':
    print("""
    ╔═══════════════════════════════════════╗
    ║   DarkCrypto Web Interface            ║
    ║   Running on: http://127.0.0.1:5000   ║
    ╚═══════════════════════════════════════╝
    """)
    app.run(host='0.0.0.0', port=5000, debug=True)
