import datetime

# VIC Cipher Encrypt + Decrypt Tool
# Based on your checkerboard (KEYBOARD)

# --- CHECKERBOARD MAPPING ---
num_to_char = {
    # Row 1 (single digits)
    "0": "K", "1": "E", "2": "Y",
    "4": "B", "5": "O", "6": "A",
    "8": "R", "9": "D",

    # Row 2 (indicator 3)
    "30": "C", "31": "F", "32": "G", "33": "H", "34": "I",
    "35": "J", "36": "L", "37": "M", "38": "N", "39": "P",

    # Row 3 (indicator 7)
    "70": "Q", "71": "S", "72": "T", "73": "U", "74": "V",
    "75": "W", "76": "X", "77": "Y", "78": "Z", "79": ".",

    # Custom space (not in original board)
    "99": " "
}

# Reverse mapping for encryption
char_to_num = {v: k for k, v in num_to_char.items()}


# --- LOGGING FUNCTION ---
def log_action(action, input_text, output_text):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("vic_history.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {action}\n")
        f.write(f"Input: {input_text}\n")
        f.write(f"Output: {output_text}\n")
        f.write("-" * 40 + "\n")


# --- ENCRYPT ---
def encrypt_vic(text):
    text = text.upper()
    result = []
    for ch in text:
        if ch in char_to_num:
            result.append(char_to_num[ch])
        else:
            result.append("??")  # unknown character
    return "".join(result)


# --- DECRYPT ---
def decrypt_vic(ciphertext):
    result = []
    i = 0
    while i < len(ciphertext):
        # Try two-digit code first
        if i + 1 < len(ciphertext):
            two = ciphertext[i:i+2]
            if two in num_to_char:
                result.append(num_to_char[two])
                i += 2
                continue

        # Try single-digit code
        one = ciphertext[i]
        if one in num_to_char:
            result.append(num_to_char[one])
        else:
            result.append("?")
        i += 1

    return "".join(result)


# --- MAIN LOOP ---
while True:
    print("\n=== VIC Cipher Tool ===")
    print("Choose an option:")
    print("E - Encrypt a sentence")
    print("D - Decrypt numbers")
    print("X - Exit program")

    choice = input("Your choice: ").strip().upper()

    if choice == "E":
        plain = input("Enter sentence to encrypt: ")
        cipher = encrypt_vic(plain)
        print("\nEncrypted:")
        print(cipher)

        log_action("ENCRYPT", plain, cipher)

    elif choice == "D":
        cipher = input("Paste numbers to decrypt: ")
        plain = decrypt_vic(cipher)
        print("\nDecrypted:")
        print(plain)

        log_action("DECRYPT", cipher, plain)

    elif choice == "X":
        print("Goodbye.")
        break

    else:
        print("Invalid choice. Use E, D, or X.")