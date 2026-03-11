import os
from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as fichier_key:
        fichier_key.write(key)

def load_key():
    return open("secret.key", "rb").read()

def encrypt_file(filename, key):
    f = Fernet(key)
    with open(filename, "rb") as file:
        file_data = file.read()
    
    encrypted_data = f.encrypt(file_data)
    
    with open(filename, "wb") as file:
        file.write(encrypted_data)

def decrypt_file(filename, key):
    f = Fernet(key)
    with open(filename, "rb") as file:
        encrypted_data = file.read()
    
    decrypted_data = f.decrypt(encrypted_data)
    
    with open(filename, "wb") as file:
        file.write(decrypted_data)



if __name__ == "__main__":
    if not os.path.exists("secret.key"):
        generate_key()
    
    key = load_key()
    
    choice = input("Voulez-vous (E)ncyptrer ou (D)ecrypter un fichier ? ").upper()
    file_to_process = input("Entrez le nom du fichier (ex: test.txt) : ")

    if choice == "E":
        encrypt_file(file_to_process, key)
        print("Fichier chiffré avec succès.")
    elif choice == "D":
        decrypt_file(file_to_process, key)
        print("Fichier déchiffré avec succès.")
    else:
        print("Choix invalide.")
