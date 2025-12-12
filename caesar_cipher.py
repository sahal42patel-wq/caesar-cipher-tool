import string

def caesar_encrypt(message, shift):
    alphabet = string.ascii_lowercase
    encrypted_message = ""

    for char in message:
        if char.lower() in alphabet:
            original_position = alphabet.index(char.lower())
            new_position = (original_position + shift) % 26
            encrypted_char = alphabet[new_position]
            
            if char.isupper():
                encrypted_message += encrypted_char.upper()
            else:
                encrypted_message += encrypted_char
        else:
            encrypted_message += char

    return encrypted_message

def caesar_decrypt(encrypted_message, shift):
    alphabet = string.ascii_lowercase
    decrypted_message = ""

    for char in encrypted_message:
        if char.lower() in alphabet:
            original_position = alphabet.index(char.lower())
            new_position = (original_position - shift) % 26
            decrypted_char = alphabet[new_position]
            
            if char.isupper():
                decrypted_message += decrypted_char.upper()
            else:
                decrypted_message += decrypted_char
        else:
            decrypted_message += char

    return decrypted_message

# --- Main Program ---
print("--- Caesar Cipher Tool ---")
text = input("Enter your message: ")
key = int(input("Enter shift key (number): "))

# Encrypt
encrypted = caesar_encrypt(text, key)
print(f"\nEncrypted: {encrypted}")

# Decrypt
decrypted = caesar_decrypt(encrypted, key)
print(f"Decrypted: {decrypted}")