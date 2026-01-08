"""
Project Title: File Encryption and Decryption System
Level: 3 (Advanced)

Objective:
- Encrypt and decrypt text files using Fernet encryption
- Ensure secure file handling
- Provide a menu-driven interface
"""

from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

# Generate encryption key
def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        print("Encryption key generated successfully.")
    else:
        print("Encryption key already exists.")

# Load encryption key
def load_key():
    return open(KEY_FILE, "rb").read()

# Encrypt a file
def encrypt_file(file_name):
    if not os.path.exists(file_name):
        print("File not found.")
        return

    key = load_key()
    fernet = Fernet(key)

    with open(file_name, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    with open(file_name + ".encrypted", "wb") as encrypted_file:
        encrypted_file.write(encrypted_data)

    print("File encrypted successfully.")

# Decrypt a file
def decrypt_file(file_name):
    if not os.path.exists(file_name):
        print("File not found.")
        return

    key = load_key()
    fernet = Fernet(key)

    with open(file_name, "rb") as encrypted_file:
        encrypted_data = encrypted_file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    output_file = "decrypted_" + file_name.replace(".encrypted", "")
    with open(output_file, "wb") as decrypted_file:
        decrypted_file.write(decrypted_data)

    print("File decrypted successfully.")

# Main menu
def main():
    print("\nWelcome to the File Encryption/Decryption Tool!")
    print("Choose an option:")
    print("1. Encrypt a file")
    print("2. Decrypt a file")

    choice = input("Enter your choice (1 or 2): ")

    generate_key()

    if choice == "1":
        file_name = input("Enter the path to the text file: ")
        encrypt_file(file_name)
    elif choice == "2":
        file_name = input("Enter the path to the encrypted file: ")
        decrypt_file(file_name)
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
