class Solution(object):
    def decryptMessage(self, s):
        def decrypt_token(token):
            word, key_str = token.split("#")
            shift = int(key_str) % 26
            decrypted = []

            for ch in word:
                offset = (ord(ch) - ord("a") - shift) % 26
                decrypted.append(chr(ord("a") + offset))

            return "".join(decrypted)

        return " ".join(decrypt_token(token) for token in s.split(" "))
        