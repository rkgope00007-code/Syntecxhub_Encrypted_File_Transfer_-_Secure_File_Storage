import os
import requests

# ==========================================================
# SERVER URL
# ==========================================================

SERVER_URL = "http://127.0.0.1:5000"

# ==========================================================
# UPLOAD FILE
# ==========================================================

def upload_file(file_path):
    """
    Upload a file to the server.
    """

    if not os.path.exists(file_path):
        print("File does not exist.")
        return

    with open(file_path, "rb") as file:

        files = {
            "file": file
        }

        response = requests.post(
            f"{SERVER_URL}/upload",
            files=files
        )

    print("\nServer Response:\n")
    try:
      print(response.json())
    except:
      print("Server returned invalid response:")
      print(response.text)


# ==========================================================
# DOWNLOAD FILE
# ==========================================================

def download_file(filename, save_folder):
    """
    Download file from server.
    """

    response = requests.get(
        f"{SERVER_URL}/download/{filename}"
    )

    if response.status_code == 200:

        save_path = os.path.join(
            save_folder,
            filename
        )

        with open(save_path, "wb") as file:
            file.write(response.content)

        print("\nDownload Successful!")

        print(f"Saved to : {save_path}")

    else:

        print(response.json())


# ==========================================================
# LIST FILES
# ==========================================================

def list_files():

    response = requests.get(
        f"{SERVER_URL}/files"
    )

    print("\nStored Files\n")

    print(response.json())


# ==========================================================
# SERVER STATUS
# ==========================================================

def server_status():

    response = requests.get(
        f"{SERVER_URL}/status"
    )

    print("\nServer Status\n")

    print(response.json())


# ==========================================================
# FILE INFORMATION
# ==========================================================

def file_information(filename):

    response = requests.get(
        f"{SERVER_URL}/file-info/{filename}"
    )

    print("\nFile Information\n")

    print(response.json())
# ==========================================================
# DELETE FILE
# ==========================================================

def delete_file(filename):
    """
    Delete a file from the server.
    """

    try:
        response = requests.delete(
            f"{SERVER_URL}/delete/{filename}"
        )

        print("\nServer Response\n")

        # Safe JSON handling
        try:
            data = response.json()
            print(data)
        except Exception:
            print("⚠ Server did not return JSON.")
            print("Raw response:")
            print(response.text)

    except Exception as e:
        print("❌ Request failed:")
        print(str(e))

# ==========================================================
# MENU
# ==========================================================

def menu():

    while True:

        print("\n" + "=" * 50)
        print("Encrypted File Transfer Client")
        print("=" * 50)

        print("1. Upload File")
        print("2. Download File")
        print("3. List Stored Files")
        print("4. File Information")
        print("5. Delete File")
        print("6. Server Status")
        print("7. Exit")

        choice = input("\nEnter choice : ")

        if choice == "1":

            file_path = input(
                "\nEnter file path : "
            )

            upload_file(file_path)

        elif choice == "2":

            filename = input(
                "\nFilename : "
            )

            folder = input(
                "Download Folder : "
            )

            if folder == "":
                folder = "downloads"

            os.makedirs(folder, exist_ok=True)

            download_file(
                filename,
                folder
            )

        elif choice == "3":

            list_files()

        elif choice == "4":

            filename = input(
                "\nFilename : "
            )

            file_information(filename)

        elif choice == "5":

            filename = input(
                "\nFilename : "
            )

            delete_file(filename)

        elif choice == "6":

            server_status()

        elif choice == "7":

            print("\nGoodbye!\n")

            break

        else:

            print("\nInvalid Choice.")


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    menu()    