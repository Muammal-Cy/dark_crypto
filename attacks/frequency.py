from collections import Counter

class Frequency:
    @staticmethod
    def analyze(text):
        text = ''.join(c for c in text if c.isalpha()).upper()
        freq = Counter(text)
        total = len(text)
        print("[+] Frequency Analysis:")
        for char, count in freq.most_common():
            print(f"  {char}: {count} ({count/total*100:.2f}%)")
