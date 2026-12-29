import os

UPLOAD_DIR = "/var/app/uploads"


def read_uploaded_file(filename: str) -> bytes:
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "rb") as f:
        return f.read()
