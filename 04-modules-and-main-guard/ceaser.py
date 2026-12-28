ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:
    if "A" <= character <= "Z":
        first_letter: str = "A"
        last_letter: str = "Z"
    elif "a" <= character <= "z":
        first_letter: str = "a"
        last_letter: str = "z"
    else:
        return character

    shifted: int = ord(character) + key
    if shifted > ord(last_letter):
        shifted -= ALPHABET_SIZE
    if shifted < ord(first_letter):
        shifted += ALPHABET_SIZE

    return chr(shifted)


def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

assert plaintext == message
