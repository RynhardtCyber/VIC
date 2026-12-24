import customtkinter as ctk
import datetime
import os

# --- UPDATED CHECKERBOARD MAPPING WITH PUNCTUATION ---
num_to_char = {
    "0": "K", "1": "E", "2": "Y",
    "4": "B", "5": "O", "6": "A",
    "8": "R", "9": "D",

    "30": "C", "31": "F", "32": "G", "33": "H", "34": "I",
    "35": "J", "36": "L", "37": "M", "38": "N", "39": "P",

    "70": "Q", "71": "S", "72": "T", "73": "U", "74": "V",
    "75": "W", "76": "X", "77": "Y", "78": "Z", "79": ".",

    "99": " ",

    # NEW punctuation
    "90": ",",
    "91": "!",
    "92": "?"
}

char_to_num = {v: k for k, v in num_to_char.items()}

# --- LOGGING ---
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
            result.append("??")
    return "".join(result)

# --- DECRYPT ---
def decrypt_vic(ciphertext):
    result = []
    i = 0
    while i < len(ciphertext):
        if i + 1 < len(ciphertext):
            two = ciphertext[i:i+2]
            if two in num_to_char:
                result.append(num_to_char[two])
                i += 2
                continue

        one = ciphertext[i]
        if one in num_to_char:
            result.append(num_to_char[one])
        else:
            result.append("?")
        i += 1

    return "".join(result)


# --- GUI SETUP ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("VIC Cipher Tool")
app.geometry("750x600")


# --- PAGE SWITCHING ---
def show_home_page():
    encrypt_frame.pack_forget()
    history_frame.pack_forget()
    delete_frame.pack_forget()
    home_frame.pack(fill="both", expand=True)

def show_encrypt_page():
    home_frame.pack_forget()
    history_frame.pack_forget()
    delete_frame.pack_forget()
    encrypt_frame.pack(fill="both", expand=True)

def show_history_page():
    home_frame.pack_forget()
    encrypt_frame.pack_forget()
    delete_frame.pack_forget()
    history_frame.pack(fill="both", expand=True)
    load_history()

def show_delete_page():
    home_frame.pack_forget()
    encrypt_frame.pack_forget()
    history_frame.pack_forget()
    delete_frame.pack(fill="both", expand=True)


# --- MENU BAR ---
menu_frame = ctk.CTkFrame(app, height=50)
menu_frame.pack(fill="x")

home_menu_btn = ctk.CTkButton(menu_frame, text="Home", width=150, command=show_home_page)
home_menu_btn.pack(side="left", padx=10, pady=10)

encrypt_menu_btn = ctk.CTkButton(menu_frame, text="Encrypt / Decrypt", width=150, command=show_encrypt_page)
encrypt_menu_btn.pack(side="left", padx=10, pady=10)

history_menu_btn = ctk.CTkButton(menu_frame, text="History", width=150, command=show_history_page)
history_menu_btn.pack(side="left", padx=10, pady=10)

delete_menu_btn = ctk.CTkButton(menu_frame, text="Delete History", width=150, command=show_delete_page)
delete_menu_btn.pack(side="left", padx=10, pady=10)


# --- HOME PAGE ---
home_frame = ctk.CTkFrame(app)

home_title = ctk.CTkLabel(home_frame, text="Welcome to the VIC Cipher Tool", font=("Arial", 26))
home_title.pack(pady=20)

home_text = (
    "This tool allows you to encrypt and decrypt messages using the VIC cipher.\n\n"
    "Features:\n"
    "- Encrypt any sentence into VIC cipher numbers\n"
    "- Decrypt VIC numbers back into readable text\n"
    "- View your encryption/decryption history\n"
    "- Wipe your history file safely\n"
    "- Uses your original VIC checkerboard mapping\n"
    "- Supports punctuation: , ! ?\n"
    "- Logs every action with timestamps\n\n"
    "Click below to begin."
)

home_label = ctk.CTkLabel(home_frame, text=home_text, font=("Arial", 16), justify="left")
home_label.pack(pady=10)

home_start_btn = ctk.CTkButton(home_frame, text="Go to Encrypt / Decrypt", command=show_encrypt_page)
home_start_btn.pack(pady=20)


# --- ENCRYPT/DECRYPT PAGE ---
encrypt_frame = ctk.CTkFrame(app)

title_label = ctk.CTkLabel(encrypt_frame, text="VIC Cipher Encrypt / Decrypt", font=("Arial", 22))
title_label.pack(pady=15)

input_label = ctk.CTkLabel(encrypt_frame, text="Input:")
input_label.pack()

input_box = ctk.CTkTextbox(encrypt_frame, width=650, height=150)
input_box.pack(pady=10)

button_frame = ctk.CTkFrame(encrypt_frame)
button_frame.pack(pady=10)

def encrypt_action():
    text = input_box.get("1.0", "end").strip()
    cipher = encrypt_vic(text)
    output_box.delete("1.0", "end")
    output_box.insert("end", cipher)
    log_action("ENCRYPT", text, cipher)

def decrypt_action():
    cipher = input_box.get("1.0", "end").strip()
    plain = decrypt_vic(cipher)
    output_box.delete("1.0", "end")
    output_box.insert("end", plain)
    log_action("DECRYPT", cipher, plain)

encrypt_button = ctk.CTkButton(button_frame, text="Encrypt", command=encrypt_action)
encrypt_button.grid(row=0, column=0, padx=10)

decrypt_button = ctk.CTkButton(button_frame, text="Decrypt", command=decrypt_action)
decrypt_button.grid(row=0, column=1, padx=10)

output_label = ctk.CTkLabel(encrypt_frame, text="Output:")
output_label.pack()

output_box = ctk.CTkTextbox(encrypt_frame, width=650, height=150)
output_box.pack(pady=10)


# --- HISTORY PAGE ---
history_frame = ctk.CTkFrame(app)

history_title = ctk.CTkLabel(history_frame, text="History Log", font=("Arial", 22))
history_title.pack(pady=15)

history_box = ctk.CTkTextbox(history_frame, width=650, height=400)
history_box.pack(pady=10)

def load_history():
    history_box.delete("1.0", "end")
    if os.path.exists("vic_history.txt"):
        with open("vic_history.txt", "r", encoding="utf-8") as f:
            history_box.insert("end", f.read())
    else:
        history_box.insert("end", "No history found.")


# --- DELETE HISTORY CONTENT PAGE ---
delete_frame = ctk.CTkFrame(app)

delete_title = ctk.CTkLabel(delete_frame, text="Wipe History Content", font=("Arial", 22))
delete_title.pack(pady=20)

delete_info = ctk.CTkLabel(delete_frame, text="Click the button below to wipe all content inside vic_history.txt.", font=("Arial", 16))
delete_info.pack(pady=10)

delete_status = ctk.CTkLabel(delete_frame, text="", font=("Arial", 16))
delete_status.pack(pady=10)

def delete_history():
    try:
        with open("vic_history.txt", "w", encoding="utf-8") as f:
            f.write("")  # wipe contents only
        delete_status.configure(text="History content wiped successfully.")
    except:
        delete_status.configure(text="Error: Could not wipe history file.")

delete_button = ctk.CTkButton(delete_frame, text="Wipe History", fg_color="red", hover_color="#8b0000", command=delete_history)
delete_button.pack(pady=20)


# --- START ON HOME PAGE ---
show_home_page()

app.mainloop()