import os
import hmac
import hashlib

from cryptography.fernet import Fernet

from config import (
    AES_KEY_FILE,
    HMAC_KEY_FILE,
)

# ==========================================================
# KEY MANAGEMENT
# ==========================================================

def generate_key():
    """
    Generate a new Fernet encryption key.
    """

    return Fernet.generate_key()


def save_key(filename):
    """
    Generate and save a key.
    """

    key = generate_key()

    with open(filename, "wb") as key_file:
        key_file.write(key)

    return key


def load_key(filename):
    """
    Load an existing key.
    """

    with open(filename, "rb") as key_file:
        return key_file.read()


def initialize_keys():
    """
    Create AES and HMAC keys if they don't exist.
    """

    if not os.path.exists(AES_KEY_FILE):
        save_key(AES_KEY_FILE)

    if not os.path.exists(HMAC_KEY_FILE):
        save_key(HMAC_KEY_FILE)


# ==========================================================
# LOAD PROJECT KEYS
# ==========================================================

initialize_keys()

AES_KEY = load_key(AES_KEY_FILE)
HMAC_KEY = load_key(HMAC_KEY_FILE)


# ==========================================================
# AES ENCRYPTION
# ==========================================================

def encrypt_data(data):
    """
    Encrypt bytes using AES (Fernet).
    """

    cipher = Fernet(AES_KEY)

    encrypted = cipher.encrypt(data)

    return encrypted


def decrypt_data(encrypted_data):
    """
    Decrypt encrypted bytes.
    """

    cipher = Fernet(AES_KEY)

    decrypted = cipher.decrypt(encrypted_data)

    return decrypted


# ==========================================================
# FILE ENCRYPTION
# ==========================================================

def encrypt_file(input_file, output_file):
    """
    Encrypt an entire file.
    """

    with open(input_file, "rb") as file:
        data = file.read()

    encrypted_data = encrypt_data(data)

    with open(output_file, "wb") as file:
        file.write(encrypted_data)


def decrypt_file(input_file, output_file):
    """
    Decrypt an encrypted file.
    """

    with open(input_file, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = decrypt_data(encrypted_data)

    with open(output_file, "wb") as file:
        file.write(decrypted_data)


# ==========================================================
# HMAC
# ==========================================================

def generate_hmac(data):
    """
    Generate SHA256 HMAC.
    """

    digest = hmac.new(
        HMAC_KEY,
        data,
        hashlib.sha256
    )

    return digest.hexdigest()


def save_hmac(data, hmac_file):
    """
    Generate and save HMAC.
    """

    file_hmac = generate_hmac(data)

    with open(hmac_file, "w") as file:
        file.write(file_hmac)

    return file_hmac


def load_hmac(hmac_file):
    """
    Read stored HMAC.
    """

    with open(hmac_file, "r") as file:
        return file.read().strip()


def verify_hmac(data, stored_hmac):
    """
    Verify file integrity.
    """

    calculated_hmac = generate_hmac(data)

    return hmac.compare_digest(
        calculated_hmac,
        stored_hmac
    )


# ==========================================================
# FILE INTEGRITY CHECK
# ==========================================================

def verify_file(file_path, hmac_file):
    """
    Verify whether a file has been tampered with.
    """

    with open(file_path, "rb") as file:
        data = file.read()

    stored_hmac = load_hmac(hmac_file)

    return verify_hmac(
        data,
        stored_hmac
    )
# ==========================================================
# CHUNKING UTILITIES
# ==========================================================

import json

from config import (
    CHUNK_FOLDER,
    HMAC_FOLDER,
    CHUNK_SIZE,
    METADATA_FILE,
)


def split_file(file_path, chunk_size=CHUNK_SIZE):
    """
    Split a file into chunks.

    Returns:
        total_chunks (int)
    """

    filename = os.path.basename(file_path)

    total_chunks = 0

    with open(file_path, "rb") as file:

        while True:

            chunk = file.read(chunk_size)

            if not chunk:
                break

            chunk_name = f"{filename}.part{total_chunks}"

            chunk_path = os.path.join(
                CHUNK_FOLDER,
                chunk_name
            )

            with open(chunk_path, "wb") as chunk_file:
                chunk_file.write(chunk)

            total_chunks += 1

    return total_chunks


# ==========================================================
# ENCRYPT CHUNKS
# ==========================================================

def encrypt_chunks(filename, total_chunks):
    """
    Encrypt every chunk and create HMAC.
    """

    for i in range(total_chunks):

        chunk_name = f"{filename}.part{i}"

        chunk_path = os.path.join(
            CHUNK_FOLDER,
            chunk_name
        )

        with open(chunk_path, "rb") as file:
            data = file.read()

        encrypted = encrypt_data(data)

        with open(chunk_path, "wb") as file:
            file.write(encrypted)

        hmac_path = os.path.join(
            HMAC_FOLDER,
            f"{chunk_name}.hmac"
        )

        save_hmac(
            encrypted,
            hmac_path
        )


# ==========================================================
# VERIFY CHUNKS
# ==========================================================

def verify_chunks(filename, total_chunks):
    """
    Verify HMAC of every encrypted chunk.
    """

    for i in range(total_chunks):

        chunk_name = f"{filename}.part{i}"

        chunk_path = os.path.join(
            CHUNK_FOLDER,
            chunk_name
        )

        hmac_path = os.path.join(
            HMAC_FOLDER,
            f"{chunk_name}.hmac"
        )

        with open(chunk_path, "rb") as file:
            encrypted = file.read()

        stored_hmac = load_hmac(hmac_path)

        if not verify_hmac(
            encrypted,
            stored_hmac
        ):
            return False

    return True


# ==========================================================
# DECRYPT CHUNKS
# ==========================================================

def decrypt_chunks(filename, total_chunks):
    """
    Decrypt every chunk.
    """

    for i in range(total_chunks):

        chunk_name = f"{filename}.part{i}"

        chunk_path = os.path.join(
            CHUNK_FOLDER,
            chunk_name
        )

        with open(chunk_path, "rb") as file:
            encrypted = file.read()

        decrypted = decrypt_data(encrypted)

        with open(chunk_path, "wb") as file:
            file.write(decrypted)


# ==========================================================
# MERGE CHUNKS
# ==========================================================

def merge_chunks(filename, output_file, total_chunks):
    """
    Merge chunks back into one file.
    """

    with open(output_file, "wb") as outfile:

        for i in range(total_chunks):

            chunk_name = f"{filename}.part{i}"

            chunk_path = os.path.join(
                CHUNK_FOLDER,
                chunk_name
            )

            with open(chunk_path, "rb") as infile:
                outfile.write(infile.read())


# ==========================================================
# METADATA
# ==========================================================

def save_metadata(filename, total_chunks):
    """
    Save upload information.
    """

    metadata = {}
    
    if os.path.exists(METADATA_FILE):
      with open(METADATA_FILE, "r") as file:
        try:
            content = file.read().strip()
            if content:
                metadata = json.loads(content)
            else:
                metadata = {}
        except json.JSONDecodeError:
            metadata = {}

    metadata[filename] = {
        "chunks": total_chunks
    }

    with open(METADATA_FILE, "w") as file:
        json.dump(
            metadata,
            file,
            indent=4
        )


def load_metadata():
    """
    Load metadata.
    """

    if not os.path.exists(METADATA_FILE):
        return {}

    with open(METADATA_FILE, "r") as file:
        return json.load(file)


# ==========================================================
# REMOVE CHUNKS
# ==========================================================

def delete_chunks(filename, total_chunks):
    """
    Delete chunk files and HMAC files.
    """

    for i in range(total_chunks):

        chunk_name = f"{filename}.part{i}"

        chunk_path = os.path.join(
            CHUNK_FOLDER,
            chunk_name
        )

        hmac_path = os.path.join(
            HMAC_FOLDER,
            f"{chunk_name}.hmac"
        )

        if os.path.exists(chunk_path):
            os.remove(chunk_path)

        if os.path.exists(hmac_path):
            os.remove(hmac_path)


# ==========================================================
# COMPLETE WORKFLOW
# ==========================================================

def secure_store(file_path):
    """
    Complete secure storage workflow.

    1. Split file
    2. Encrypt chunks
    3. Generate HMAC
    4. Save metadata

    Returns:
        total_chunks
    """

    filename = os.path.basename(file_path)

    total_chunks = split_file(file_path)

    encrypt_chunks(
        filename,
        total_chunks
    )

    save_metadata(
        filename,
        total_chunks
    )

    return total_chunks


def retrieve_file(filename, output_file):
    """
    Restore original file.

    1. Verify HMAC
    2. Decrypt chunks
    3. Merge chunks

    Returns:
        True on success
        False if integrity fails
    """

    metadata = load_metadata()

    if filename not in metadata:
        return False

    total_chunks = metadata[filename]["chunks"]

    if not verify_chunks(
        filename,
        total_chunks
    ):
        return False

    decrypt_chunks(
        filename,
        total_chunks
    )

    merge_chunks(
        filename,
        output_file,
        total_chunks
    )
    delete_chunks(filename, total_chunks)
    return True