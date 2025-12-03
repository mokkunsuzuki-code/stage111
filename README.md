# Stage111 – Quantum-Safe File Transfer (Images / PDF / Any Binary)

Stage111 extends the QSP-108 quantum-safe encryption protocol  
(HKDF-SHA256 + AES-256-GCM + AAD) to support **any type of binary file**,  
including:

- PNG / JPG images  
- PDF documents  
- Text files  
- Any binary blob  

This stage demonstrates **quantum-safe file encryption + secure TCP transfer**,  
with full integrity checking via AES-GCM authentication tag.

---

## 🔐 Features

- QSP-108 encryption (HKDF + AES-256-GCM)
- Full support for binary formats (images / PDFs / any file)
- MIME type detection and AAD binding
- Metadata integrity (filename + MIME + protocol)
- TCP-based encrypted transport
- Secure reconstruction of the file on the server
- Easy upgrade path to real QKD keys

---

## 📁 Folder Structure

stage111/
├── qsp_108_protocol.py # Stage108 cryptographic protocol (required)
├── client111.py # Encrypts & sends binary files
├── server111.py # Receives & decrypts binary files
├── sample_message.txt # Example file
├── received_files/ # Output folder (auto-created)
├── README.md
└── SPEC_111.md # Technical specification

yaml
コードをコピーする

---

## ▶ How to Run (Demo)

### 1. Prepare any file in the folder

Examples:
sample_message.txt
test_image.png
document.pdf

javascript
コードをコピーする

Set the file name inside `client111.py`:

```python
FILE_TO_SEND = "test_image.png"
2. Start the server (Terminal #1)
bash
コードをコピーする
cd stage111
python3 server111.py
3. Start the client (Terminal #2)
bash
コードをコピーする
cd stage111
python3 client111.py
4. Result
The server will create:

php-template
コードをコピーする
received_files/<original_filename>
And the file will be fully restored after
quantum-safe encryption + authenticated decryption.

🧠 Technical Summary
AES-256-GCM (AEAD) ensures confidentiality + integrity

HKDF-SHA256 derives a session key from QKD-compatible material

AAD includes filename + MIME type to prevent tampering

JSON-based ciphertext with nonce/ciphertext/tag

TCP transport fully separated from crypto core

This system is equivalent to a mini secure file-transfer framework,
compatible with future QKD hardware.

ライセンス（MIT License）
MIT License
Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”)…

(以下 MIT ライセンス全文)