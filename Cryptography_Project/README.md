# Secure Cryptography Application

## Project Overview
The Secure Cryptography Application is a Python-based application that demonstrates three important cryptographic algorithms: AES, RSA and SHA-256.

It provides a simple graphical interface where users can encrypt messages, decrypt encrypted messages and generate hash values.

## Objectives
- Understand encryption and decryption techniques.
- Implement AES symmetric encryption.
- Implement RSA asymmetric encryption.
- Generate SHA-256 hash values.
- Verify message integrity.
- Develop a user-friendly cryptography application.

## Technologies Used
- Python 3.13
- Tkinter
- PyCryptodome
- Hashlib

## Features

### 1. AES Encryption and Decryption
Uses the Advanced Encryption Standard (AES) with GCM mode to encrypt and decrypt messages using a secret key.

### 2. RSA Encryption and Decryption
Uses RSA public-key cryptography to encrypt messages with a public key and decrypt them with a private key.

### 3. SHA-256 Hashing
Generates a 256-bit hash value to verify message integrity and detect modifications.

## Project Files
- main.py – Main graphical application.
- aes_encryption.py – AES implementation.
- rsa_encryption.py – RSA implementation.
- hashing.py – SHA-256 implementation.
- test_aes.py – AES testing.
- test_rsa.py – RSA testing.
- test_hashing.py – Hashing testing.

## Installation

Install the required library:

```bash
python -m pip install pycryptodome
```

## How to Run

Run the following command:

```bash
python main.py
```

The graphical application will open with three tabs: AES, RSA and SHA-256.

## Conclusion
This project demonstrates the practical implementation of symmetric encryption, asymmetric encryption and cryptographic hashing using Python. It provides a basic understanding of how cryptographic techniques help protect information and verify data integrity.

## Disclaimer
This application is developed for educational and demonstration purposes. It is not intended for protecting production or highly sensitive data.