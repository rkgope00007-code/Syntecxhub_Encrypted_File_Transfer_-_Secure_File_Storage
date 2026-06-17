import os
import json

from flask import (
    Flask,
    request,
    jsonify,
    send_file
)

from config import (
    HOST,
    PORT,
    DEBUG,
    UPLOAD_FOLDER,
    DOWNLOAD_FOLDER,
    ENCRYPTED_FOLDER,
    CHUNK_FOLDER,
    HMAC_FOLDER,
    METADATA_FILE
)

from crypto_utils import (
    secure_store,
    retrieve_file,
    load_metadata,
    delete_chunks
)

# ==========================================================
# CREATE FLASK APP
# ==========================================================

app = Flask(__name__)

# ==========================================================
# HOME ROUTE
# ==========================================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "project": "Encrypted File Transfer",
        "status": "Server Running",
        "version": "2.0"
    })

# ==========================================================
# UPLOAD FILE
# ==========================================================

@app.route("/upload", methods=["POST"])
def upload_file():

    # Check whether a file is included
    if "file" not in request.files:

        return jsonify({
            "success": False,
            "message": "No file uploaded."
        }), 400

    uploaded_file = request.files["file"]

    # Check whether a filename exists
    if uploaded_file.filename == "":

        return jsonify({
            "success": False,
            "message": "Empty filename."
        }), 400

    # Save uploaded file temporarily
    upload_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.filename
    )

    uploaded_file.save(upload_path)

    # Encrypt + Split + Create HMAC + Store
    total_chunks = secure_store(upload_path)
    os.remove(upload_path)

    return jsonify({

        "success": True,

        "message": "File uploaded successfully.",

        "filename": uploaded_file.filename,

        "chunks": total_chunks

    })

# ==========================================================
# DOWNLOAD FILE
# ==========================================================

@app.route("/download/<filename>", methods=["GET"])
def download_file(filename):

    output_path = os.path.join(
        DOWNLOAD_FOLDER,
        filename
    )

    restored = retrieve_file(
        filename,
        output_path
    )

    if not restored:

        return jsonify({

            "success": False,

            "message": "Integrity verification failed."

        }), 400

    return send_file(

        output_path,

        as_attachment=True

    )

# ==========================================================
# LIST STORED FILES
# ==========================================================

@app.route("/files", methods=["GET"])
def list_files():
    """
    List all securely stored files.
    """

    metadata = load_metadata()

    return jsonify({

        "success": True,

        "total_files": len(metadata),

        "files": list(metadata.keys())

    })

# ==========================================================
# FILE INFORMATION
# ==========================================================

@app.route("/file-info/<filename>", methods=["GET"])
def file_info(filename):
    """
    Get file info from metadata (correct secure system).
    """

    metadata = load_metadata()

    if filename not in metadata:
        return jsonify({
            "success": False,
            "message": "File not found in secure storage."
        }), 404

    file_data = metadata[filename]

    return jsonify({
        "success": True,
        "filename": filename,
        "chunks": file_data["chunks"]
    })


# ==========================================================
# DELETE FILE
# ==========================================================

@app.route("/delete/<filename>", methods=["DELETE"])
def delete_file(filename):

    try:
        import json
        import os

        metadata = load_metadata()

        # Step 1: check file exists
        if filename not in metadata:
            return jsonify({
                "success": False,
                "message": "File not found in metadata."
            }), 404

        total_chunks = metadata[filename]["chunks"]

        # Step 2: delete chunk files safely
        for i in range(total_chunks):

            chunk_name = f"{filename}.part{i}"

            chunk_path = os.path.join(CHUNK_FOLDER, chunk_name)
            hmac_path = os.path.join(HMAC_FOLDER, f"{chunk_name}.hmac")

            if os.path.exists(chunk_path):
                os.remove(chunk_path)

            if os.path.exists(hmac_path):
                os.remove(hmac_path)

        # Step 3: update metadata
        del metadata[filename]

        with open(METADATA_FILE, "w") as file:
            json.dump(metadata, file, indent=4)

        return jsonify({
            "success": True,
            "message": f"{filename} deleted successfully."
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

# ==========================================================
# SERVER STATUS
# ==========================================================

@app.route("/status", methods=["GET"])
def server_status():
    """
    Health check endpoint.
    """

    return jsonify({

        "status": "Online",

        "server": "Encrypted File Transfer",

        "version": "2.0"

    })


# ==========================================================
# ERROR HANDLERS
# ==========================================================

@app.errorhandler(404)
def page_not_found(error):

    return jsonify({

        "success": False,

        "message": "Endpoint not found."

    }), 404


@app.errorhandler(500)
def internal_error(error):

    return jsonify({

        "success": False,

        "message": "Internal server error."

    }), 500


# ==========================================================
# START SERVER
# ==========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("Encrypted File Transfer Server")
    print("=" * 50)
    print(f"Server running on http://{HOST}:{PORT}")
    print("=" * 50)

    app.run(

        host=HOST,

        port=PORT,

        debug=DEBUG

    )
