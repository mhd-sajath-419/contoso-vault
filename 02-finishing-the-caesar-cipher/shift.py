ALPHABET_SIZE = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = ""

for character in message:
    if "A" <= character <= "Z":
        shifted: int = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    else:
        ciphertext += character

print("Ciphertext:", ciphertext)

plaintext: str = ""

for character in ciphertext:
    if "A" <= character <= "Z":
        shifted: int = ord(character) - key
        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    else:
        plaintext += character

print("Plaintext:", plaintext)

assert message == plaintext, "The encryption-decryption loop doesn't close."


message: str = input("Message: ")
key: int = int(input("Key: "))

# Encryption
ciphertext: str = ""
char: str = ""
shifted: int = 0

for char in message:
    if char.isupper():
        shifted = ord(char) + key

        if shifted > ord("Z"):
            shifted -= 26

        ciphertext += chr(shifted)

    elif char.islower():
        shifted = ord(char) + key

        if shifted > ord("z"):
            shifted -= 26

        ciphertext += chr(shifted)

    else:
        ciphertext += char

print(f"Ciphertext: {ciphertext}")

# Decryption
plaintext: str = ""

for char in ciphertext:
    if char.isupper():
        shifted = ord(char) - key

        if shifted < ord("A"):
            shifted += 26

        plaintext += chr(shifted)

    elif char.islower():
        shifted = ord(char) - key

        if shifted < ord("a"):
            shifted += 26

        plaintext += chr(shifted)

    else:
        plaintext += char

print(f"Plaintext: {plaintext}")

assert plaintext == message
