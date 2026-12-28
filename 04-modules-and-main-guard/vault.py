from ceaser import decrypt, encrypt


if __name__ == "__main__":
 while True:
  print("1. Encrypt")
  print("2. Decrypt")
  print("3. Quit")
  choice: str = input("Choice: ")

  if choice == "1":
        message: str = input("Message: ")
        key: int = int(input("Key: "))
        ciphertext: str = encrypt(
        message, key
        )
        print("Ciphertext:", ciphertext)
  elif choice == "2":
    ciphertext = input("Ciphertext: ")
    key = int(input("Key: "))
    plaintext: str = decrypt(
        ciphertext, key
    )
    print("Plaintext:", plaintext)
  elif choice == "3":
    print("Goodbye.")
    break

  else:
    print("Invalid choice.")



from ceaser import encrypt, decrypt

KEY_MIN: int = 1
KEY_MAX: int = 25
MAX_ATTEMPTS: int = 3

def create_document(documents: list[dict], title: str, body: str, key: int) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key)
    }

    documents.append(document)
    return document

def check_key(document: dict, key: int) -> bool:
    result: str = decrypt(document["check"], key)

    if result == "CONTOSO-VAULT":
        return True
    else:
        return False

def find_document(documents: list[dict], number: int) -> dict | None:
    for document in documents:
        if document["id"] == number:
            return document

    return None

def main() -> None:
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")

        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")
            key: int = int(input("Key: "))

            while key < KEY_MIN or key > KEY_MAX:
                print("Key must be from 1 to 25.")
                key = int(input("Key: "))

            document: dict = create_document(documents, title, body, key)
            print(f"Saved document {document['id']}.")

        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    print(f"{document['id']}. {document['title']}")

        elif choice == "3":
            number: int = int(input("ID: "))
            found: dict | None = find_document(documents, number)

            if found is None:
                print("No such document.")
            else:
                for attempt in range(MAX_ATTEMPTS):
                    key: int = int(input("Key: "))

                    if check_key(found, key):
                        body: str = decrypt(found["body"], key)
                        print(f"Body: {body}")
                        break
                    else:
                        print("Wrong key.")
                else:
                    print("Too many attempts.")

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()