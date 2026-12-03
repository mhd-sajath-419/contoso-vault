
def shift_char(character: str, key: int) -> str:
    result: str = character

    if "A" <= character <= "Z":
        shifted: int = ord(character) + key

        if shifted > ord("Z"):
            shifted -= 26

        if shifted < ord("A"):
            shifted += 26

        result = chr(shifted)

    elif "a" <= character <= "z":
        shifted: int = ord(character) + key

        if shifted > ord("z"):
            shifted -= 26

        if shifted < ord("a"):
            shifted += 26

        result = chr(shifted)

    return result


def encrypt(message: str, key: int) -> str:
    result: str = ""
    character: str = ""

    for character in message:
        result += shift_char(character, key)

    return result


def decrypt(ciphertext: str, key: int) -> str:
    plaintext: str = encrypt(ciphertext, -key)

    return plaintext


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
plaintext: str = decrypt(ciphertext, key)

print("Ciphertext: " + ciphertext)
print("Plaintext: " + plaintext)

assert plaintext == message
