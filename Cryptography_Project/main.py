
import tkinter as tk
from tkinter import ttk, messagebox

from aes_encryption import encrypt_message, decrypt_message
from rsa_encryption import generate_keys, encrypt_rsa, decrypt_rsa
from hashing import generate_hash, verify_hash


public_key = None
private_key = None


# Main Window
root = tk.Tk()
root.title("Secure Cryptography Application")
root.geometry("750x600")
root.configure(bg="#172033")


# Heading
heading = tk.Label(
    root,
    text="SECURE CRYPTOGRAPHY TOOL",
    font=("Arial", 22, "bold"),
    bg="#172033",
    fg="white"
)
heading.pack(pady=20)

subtitle = tk.Label(
    root,
    text="AES | RSA | SHA-256",
    font=("Arial", 12),
    bg="#172033",
    fg="#55D6BE"
)
subtitle.pack(pady=5)


# Tabs
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=20)


# ================= AES TAB =================

aes_tab = tk.Frame(notebook, bg="#243149")
notebook.add(aes_tab, text="AES Encryption")

tk.Label(
    aes_tab, text="Enter Message:",
    bg="#243149", fg="white"
).pack(pady=8)

aes_message = tk.Entry(aes_tab, width=75)
aes_message.pack(pady=5)

tk.Label(
    aes_tab, text="Enter AES Key (16, 24 or 32 characters):",
    bg="#243149", fg="white"
).pack(pady=8)

aes_key = tk.Entry(aes_tab, width=50)
aes_key.pack(pady=5)

aes_output = tk.Text(aes_tab, height=8, width=75)
aes_output.pack(pady=15)


def aes_encrypt():
    try:
        message = aes_message.get()
        key = aes_key.get()

        if not message:
            raise ValueError("Please enter a message.")

        encrypted = encrypt_message(message, key)

        aes_output.delete("1.0", tk.END)
        aes_output.insert(tk.END, encrypted)

    except Exception as e:
        messagebox.showerror("AES Error", str(e))


def aes_decrypt():
    try:
        encrypted = aes_output.get("1.0", tk.END).strip()
        key = aes_key.get()

        if not encrypted:
            raise ValueError("Please enter encrypted text in the output box.")

        decrypted = decrypt_message(encrypted, key)

        messagebox.showinfo("Decrypted Message", decrypted)

    except Exception as e:
        messagebox.showerror("AES Error", str(e))


tk.Button(
    aes_tab, text="Encrypt Message",
    command=aes_encrypt, bg="#55D6BE"
).pack(pady=5)

tk.Button(
    aes_tab, text="Decrypt Message",
    command=aes_decrypt, bg="#55D6BE"
).pack(pady=5)


# ================= RSA TAB =================

rsa_tab = tk.Frame(notebook, bg="#243149")
notebook.add(rsa_tab, text="RSA Encryption")

tk.Label(
    rsa_tab, text="Enter Message:",
    bg="#243149", fg="white"
).pack(pady=8)

rsa_message = tk.Entry(rsa_tab, width=75)
rsa_message.pack(pady=5)

rsa_output = tk.Text(rsa_tab, height=8, width=75)
rsa_output.pack(pady=15)


def rsa_encrypt():
    global public_key, private_key

    try:
        message = rsa_message.get()

        if not message:
            raise ValueError("Please enter a message.")

        public_key, private_key = generate_keys()

        encrypted = encrypt_rsa(message, public_key)

        rsa_output.delete("1.0", tk.END)
        rsa_output.insert(tk.END, encrypted)

        messagebox.showinfo(
            "Success",
            "RSA keys generated and message encrypted!"
        )

    except Exception as e:
        messagebox.showerror("RSA Error", str(e))


def rsa_decrypt():
    try:
        if private_key is None:
            raise ValueError("Encrypt a message first to generate RSA keys.")

        encrypted = rsa_output.get("1.0", tk.END).strip()

        if not encrypted:
            raise ValueError("No encrypted message found.")

        decrypted = decrypt_rsa(encrypted, private_key)

        messagebox.showinfo("Decrypted Message", decrypted)

    except Exception as e:
        messagebox.showerror("RSA Error", str(e))


tk.Button(
    rsa_tab, text="Encrypt Using RSA",
    command=rsa_encrypt, bg="#55D6BE"
).pack(pady=5)

tk.Button(
    rsa_tab, text="Decrypt Using RSA",
    command=rsa_decrypt, bg="#55D6BE"
).pack(pady=5)


# ================= SHA-256 TAB =================

hash_tab = tk.Frame(notebook, bg="#243149")
notebook.add(hash_tab, text="SHA-256 Hashing")

tk.Label(
    hash_tab, text="Enter Message:",
    bg="#243149", fg="white"
).pack(pady=10)

hash_message = tk.Entry(hash_tab, width=75)
hash_message.pack(pady=5)

hash_output = tk.Text(hash_tab, height=5, width=75)
hash_output.pack(pady=15)


def create_hash():
    message = hash_message.get()

    if not message:
        messagebox.showerror("Error", "Please enter a message.")
        return

    result = generate_hash(message)

    hash_output.delete("1.0", tk.END)
    hash_output.insert(tk.END, result)


def check_hash():
    message = hash_message.get()
    original_hash = hash_output.get("1.0", tk.END).strip()

    if not message or not original_hash:
        messagebox.showerror(
            "Error", "Enter a message and generate its hash first."
        )
        return

    result = verify_hash(message, original_hash)

    if result:
        messagebox.showinfo("Verification", "Message is unchanged!")
    else:
        messagebox.showwarning("Verification", "Message has been modified!")


tk.Button(
    hash_tab, text="Generate SHA-256 Hash",
    command=create_hash, bg="#55D6BE"
).pack(pady=5)

tk.Button(
    hash_tab, text="Verify Hash",
    command=check_hash, bg="#55D6BE"
).pack(pady=5)


# Run Application
root.mainloop()

