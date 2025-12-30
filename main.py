def vigenere_encrypt(plaintext, key):
    encrypted = []
    key_index = 0
    key = key.upper()

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            if char.isupper():
                base = ord('A')
                enc_char = chr((ord(char) - base + shift) % 26 + base)
            else:
                base = ord('a')
                enc_char = chr((ord(char) - base + shift) % 26 + base)

            encrypted.append(enc_char)
            key_index += 1
        else:
            encrypted.append(char)

    return "".join(encrypted)


def vigenere_decrypt(ciphertext, key):
    decrypted = []
    key_index = 0
    key = key.upper()

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            if char.isupper():
                base = ord('A')
                dec_char = chr((ord(char) - base - shift) % 26 + base)
            else:
                base = ord('a')
                dec_char = chr((ord(char) - base - shift) % 26 + base)

            decrypted.append(dec_char)
            key_index += 1
        else:
            decrypted.append(char)

    return "".join(decrypted)


if __name__ == "__main__":
    text = "HELLO WORLD"
    key = "KEY"

    enc = vigenere_encrypt(text, key)
    dec = vigenere_decrypt(enc, key)

    print(f"Original: {text}")
    print(f"Encrypted: {enc}")
    print(f"Decrypted: {dec}")