import os

# =========================================================
# Base Project Directory
# =========================================================

# Absolute path to the project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =========================================================
# Folder Paths
# =========================================================

# Folder where uploaded files are temporarily stored
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# Folder where encrypted files are stored
ENCRYPTED_FOLDER = os.path.join(BASE_DIR, "encrypted_storage")

# Folder containing encrypted chunks
CHUNK_FOLDER = os.path.join(ENCRYPTED_FOLDER, "chunks")

# Folder containing HMAC files
HMAC_FOLDER = os.path.join(ENCRYPTED_FOLDER, "hmacs")

# Folder where downloaded/decrypted files are saved
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")

# Folder for encryption keys
KEY_FOLDER = os.path.join(BASE_DIR, "keys")

# =========================================================
# Key Files
# =========================================================

AES_KEY_FILE = os.path.join(KEY_FOLDER, "aes.key")
HMAC_KEY_FILE = os.path.join(KEY_FOLDER, "hmac.key")

# =========================================================
# Metadata File
# =========================================================

METADATA_FILE = os.path.join(ENCRYPTED_FOLDER, "metadata.json")

# =========================================================
# Chunk Configuration
# =========================================================

# 1 MB chunk size
CHUNK_SIZE = 1024 * 1024

# =========================================================
# Flask Server Configuration
# =========================================================

HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# =========================================================
# Automatically Create Required Folders
# =========================================================

REQUIRED_FOLDERS = [
    UPLOAD_FOLDER,
    ENCRYPTED_FOLDER,
    CHUNK_FOLDER,
    HMAC_FOLDER,
    DOWNLOAD_FOLDER,
    KEY_FOLDER,
]

for folder in REQUIRED_FOLDERS:
    os.makedirs(folder, exist_ok=True)