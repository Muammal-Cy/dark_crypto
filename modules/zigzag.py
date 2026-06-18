class Zigzag:
    @staticmethod
    def encrypt(text, rails=2):
        if rails == 1:
            return text
        fence = [[] for _ in range(rails)]
        rail, direction = 0, 1
        for char in text:
            fence[rail].append(char)
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction *= -1
        return ''.join([''.join(r) for r in fence])
    
    @staticmethod
    def decrypt(text, rails=2):
        if rails == 1:
            return text
        pattern = []
        rail, direction = 0, 1
        for _ in range(len(text)):
            pattern.append(rail)
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction *= -1
        rail_lengths = [pattern.count(r) for r in range(rails)]
        chars = []
        idx = 0
        for length in rail_lengths:
            chars.append(text[idx:idx+length])
            idx += length
        result = []
        for rail in pattern:
            result.append(chars[rail][0])
            chars[rail] = chars[rail][1:]
        return ''.join(result)
