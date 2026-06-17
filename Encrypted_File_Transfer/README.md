# Encrypted File Transfer & Secure File Storage

## Overview

This project is a secure file transfer and storage system built using Python and Flask.  
It provides encryption, integrity checking, chunk-based storage, and secure client-server communication.

The system ensures:
- Confidentiality using AES encryption
- Integrity using HMAC verification
- Secure chunk-based file storage
- Metadata tracking for file management
- Client-server architecture for file operations

---

## Features

- AES encryption for files
- HMAC-based integrity verification
- File chunking for large file handling
- Secure storage of encrypted chunks
- Metadata tracking using JSON
- Flask REST API server
- CLI-based client application
- Upload, download, list, and delete functionality
- Secure file deletion (chunks + metadata)

---

## Project Structure
Encrypted_File_Transfer/
│
├── server.py
├── client.py
├── crypto_utils.py
├── config.py
├── requirements.txt
│
├── uploads/
├── encrypted_storage/
│ ├── chunks/
│ ├── hmacs/
│ └── metadata.json
│
├── downloads/
│
├── keys/
│ ├── aes.key
│ └── hmac.key
│
├── screenshots/
└── README.md

---

## Installation

### 1. Clone the repository

### 2. Install dependencies

---

## Running the Project

### Start the server

Server runs at:
http://127.0.0.1:5000

---

### Start the client

---

## How It Works

### 1. Upload File
- Client sends file to server
- Server stores file temporarily in uploads/

### 2. Encryption Process
- File is split into chunks
- Each chunk is encrypted using AES
- HMAC is generated for each chunk

### 3. Secure Storage
- Encrypted chunks stored in encrypted_storage/chunks/
- HMAC stored in encrypted_storage/hmacs/
- Metadata stored in metadata.json

### 4. Download File
- Server reconstructs encrypted chunks
- Verifies integrity using HMAC
- Decrypts and sends file to client

### 5. Delete File
- Removes chunks from storage
- Deletes HMAC files
- Updates metadata safely

---

## Client Menu
1.Upload File
2.Download File
3.List Stored Files
4.File Information
5.Delete File
6.Server Status
7.Exit

---

## Security Features

- AES Encryption for confidentiality
- HMAC for integrity verification
- Chunk-based secure storage
- Metadata tracking system
- Safe file deletion mechanism

---

## Future Improvements

- JWT Authentication system
- Web dashboard (React frontend)
- Resume interrupted uploads
- Cloud deployment (AWS / Render)
- User-based file access control

---

## Tech Stack

- Python
- Flask
- Cryptography
- HMAC
- File Handling (OS module)

---

## Author

Project: Encrypted File Transfer & Secure Storage System  
Domain: Cybersecurity 