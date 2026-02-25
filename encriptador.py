"""
Caesar Cipher - Encryption and Decryption
E(x) = (x + n) mod 26 | D(x) = (x - n) mod 26
"""

ALPHABET_SIZE = 26  # Total letters in the alphabet


def shift_character(character, shift_value, alphabet_start):
    """Shifts a character by shift_value positions within its alphabet."""
    position = ord(character) - alphabet_start
    new_position = (position + shift_value) % ALPHABET_SIZE
    return chr(new_position + alphabet_start)


def encrypt_text(plain_text, shift_key):
    """Encrypts text using Caesar cipher: E(x) = (x + n) mod 26"""
    encrypted_result = ""
    
    for character in plain_text:
        if 'a' <= character <= 'z':
            encrypted_result += shift_character(character, shift_key, ord('a'))
        elif 'A' <= character <= 'Z':
            encrypted_result += shift_character(character, shift_key, ord('A'))
        else:
            encrypted_result += character  # Keep spaces and punctuation unchanged
    
    return encrypted_result


def decrypt_text(cipher_text, shift_key):
    """Decrypts text using Caesar cipher: D(x) = (x - n) mod 26"""
    return encrypt_text(cipher_text, -shift_key)


def main():
    print("\n=== CAESAR CIPHER ===")
    
    while True:
        user_choice = input("\n[E]ncrypt [D]ecrypt [Q]uit: ").strip().upper()
        
        if user_choice == 'Q':
            print("Goodbye!")
            break
        if user_choice not in ['E', 'D']:
            print("Invalid option.")
            continue
        
        input_text = input("Text: ")
        try:
            shift_key = int(input("Shift (1-26): "))
            if shift_key < 1 or shift_key > 26:
                print("Shift must be between 1 and 26.")
                continue
        except ValueError:
            print("Invalid number.")
            continue
        
        if user_choice == 'E':
            result = encrypt_text(input_text, shift_key)
            print(f"Encrypted: {result}")
        else:
            result = decrypt_text(input_text, shift_key)
            print(f"Decrypted: {result}")


if __name__ == "__main__":
    main()
