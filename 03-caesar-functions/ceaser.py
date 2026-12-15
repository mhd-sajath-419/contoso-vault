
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


def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    base: str = "A" if character.isupper() else "a"
    shifted: int = (ord(character) - ord(base) + key) % 26
    return chr(ord(base) + shifted)

def encrypt(message: str, key: int) -> str:
    result: str = ""
    for character in message:
        result += shift_char(character, key)
    return result

def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print(f"Ciphertext: {ciphertext}")

plaintext: str = decrypt(ciphertext, key)
print(f"Plaintext: {plaintext}")

assert plaintext == message