# 🔐 Hybrid Encryption Web Application

---
## What This Tool Does

This web application allows users to:

Encrypt any file using AES-256

Secure the AES key using RSA-2048

Download encrypted outputs

Decrypt files only when correct key files are provided

It demonstrates how Hybrid Encryption works in a practical file-processing environment.

---

## Objective

The goal of this project is to demonstrate:

1.The practical implementation of hybrid cryptography

2.The difference between symmetric and asymmetric encryption

3.How secure key wrapping works

4.How encrypted file exchange systems operate

This project simulates how secure systems protect files before storage or transfer.

---

## Hybrid Encryption

Hybrid Encryption is a cryptographic approach that combines:

- Symmetric encryption (AES)
- Asymmetric encryption (RSA)

It is widely used in modern security systems such as HTTPS, TLS, cloud storage, and encrypted messaging.

---

## AES (Advanced Encryption Standard)

AES is a **symmetric encryption algorithm**.

This means the same key is used to encrypt and decrypt data.

### Why AES?

- Very fast
- Secure
- Efficient for large files
- Globally standardized (NIST approved)

### AES-256

This project uses AES-256.

A 256-bit key means:

2^256 possible key combinations.

This number is astronomically large, making brute-force attacks computationally infeasible.

### Mode Used: CFB (Cipher Feedback Mode)

AES operates in modes. We use CFB mode because:

- It does not require padding
- It works well for file encryption
- It uses an Initialization Vector (IV)

### Initialization Vector (IV)

The IV:

- Is randomly generated
- Ensures identical files encrypted twice produce different ciphertext
- Prevents pattern detection attacks

---

## RSA (Rivest-Shamir-Adleman)

RSA is an **asymmetric encryption algorithm**.

It uses two keys:

- Public Key
- Private Key

### Public Key

Used to encrypt data.
Can be shared openly.

### Private Key

Used to decrypt data.
Must remain secret.

### RSA-2048

This project uses RSA-2048.

2048-bit keys are currently considered secure against classical factorization attacks.

### OAEP Padding

RSA encryption uses OAEP padding with SHA-256.

OAEP:

- Prevents chosen-ciphertext attacks
- Adds randomness to RSA encryption
- Strengthens overall security

---

## Why Hybrid Encryption?

Using AES alone requires securely sharing the secret key.

Using RSA alone is inefficient for large files.

Hybrid encryption solves this by:

1. Generating a random AES key.
2. Encrypting the file using AES.
3. Encrypting the AES key using RSA.
4. Storing encrypted file + encrypted key.

This is the same principle used in:

- TLS handshake
- Secure file transfer
- Cloud encryption systems

---

## Encryption Process

1. User uploads a file.
2. System generates:
   - 256-bit AES key
   - 16-byte IV
3. File is encrypted using AES.
4. AES key is encrypted using RSA public key.
5. User downloads:
   - encrypted_file.enc
   - encrypted_key.key
   - iv.iv

---

## Decryption Process

1. User uploads:
   - .enc file
   - .key file
   - .iv file
2. RSA private key decrypts AES key.
3. AES key decrypts the file.
4. Original file is restored.

---

## Security Considerations

- Encrypted files are useless without the private key.
- AES-256 is resistant to brute-force attacks.
- RSA-2048 protects key exchange.
- Random IV prevents repeated ciphertext patterns.

If the private key is compromised, encrypted data can be decrypted.

---

## How To Run

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open browser:

http://127.0.0.1:5000

---

## Project Structure

```
Hybrid-Encryption-Web-Tool/
│
├── templates/
│   ├── home.html
│   ├── encrypt.html
│   └── decrypt.html
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```
