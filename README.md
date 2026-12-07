# Cryptography Algorithms Implementation

## 1. Project Overview

This project is a Python-based cryptography application that demonstrates the implementation of three important cryptographic algorithms: AES (Advanced Encryption Standard), RSA (Rivest-Shamir-Adleman), and SHA-256 (Secure Hash Algorithm 256-bit).

The application allows users to encrypt and decrypt messages using AES and RSA algorithms and generate SHA-256 hashes to verify data integrity.

## 2. Project Objectives

- To understand the working of cryptographic algorithms.
- To implement AES and RSA encryption and decryption.
- To generate SHA-256 hashes for data integrity verification.
- To develop a simple graphical user interface using Python.
- To understand the importance of secure communication and data protection.

## 3. Features

### 1. AES Encryption and Decryption
- Uses Advanced Encryption Standard (AES).
- Encrypts messages to protect confidential information.
- Decrypts encrypted messages using the appropriate key.

### 2. RSA Encryption and Decryption
- Uses public-key cryptography.
- Generates public and private keys.
- Encrypts and decrypts messages using RSA keys.

### 3. SHA-256 Hashing
- Generates a 256-bit hash value.
- Converts input text into a unique hash representation.
- Helps verify data integrity.

## 4. Technologies Used

- Programming Language: Python
- Cryptographic Library: PyCryptodome
- Hashing Library: hashlib
- GUI: Python (Tkinter, if used)
- Development Environment: Visual Studio Code
- Version Control: GitHub

## 5. Project Structure

```text
Cryptography_Project/
│
├── main.py
├── aes_encryption.py
├── rsa_encryption.py
├── hashing.py
├── test_aes.py
├── test_rsa.py
├── test_hashing.py
├── README.md
│
└── screenshots/
```

## 6. Installation

1. Install Python on your computer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Install the required library:

```bash
pip install pycryptodome
```

## 7. How to Run

Open the terminal in the project directory and execute:

```bash
python main.py
```

The application will open and allow users to explore AES encryption, RSA encryption and SHA-256 hashing.

## 8. Testing

The project includes separate test files:

- test_aes.py
- test_rsa.py
- test_hashing.py

These files are used to test the respective cryptographic functionalities.

## 9. Application Screenshots

The screenshots folder contains images demonstrating the application's interface and the outputs of AES, RSA and SHA-256 operations.

## 10. Conclusion

This project provides practical knowledge of cryptography and information security. It demonstrates how AES and RSA protect sensitive information through encryption and how SHA-256 supports data integrity verification.

Through this project, I gained practical experience in Python programming, encryption, decryption, hashing and basic cybersecurity concepts.

## 11. Author

Developed as part of a Cybersecurity Internship Project.
