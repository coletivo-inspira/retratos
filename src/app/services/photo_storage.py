import hashlib
from shutil import copyfileobj
from uuid import uuid4
from pathlib import Path
from datetime import datetime
from fastapi import UploadFile

STORAGE_ROOT = Path("storage/photos")
IMAGE_SUFFIXES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
}


def calculate_hash(file: UploadFile) -> str:
    hash_sha256 = hashlib.sha256()
    file.file.seek(0)
    for chunk in iter(lambda: file.file.read(8192), b""):
        hash_sha256.update(chunk)
    file.file.seek(0)
    return hash_sha256.hexdigest()

def save_photo_file(file: UploadFile) -> tuple[str, str]:
    now = datetime.utcnow()
    year = str(now.year)
    month = f"{now.month:02d}"
    target_dir = STORAGE_ROOT / year / month
    target_dir.mkdir(parents=True, exist_ok=True)
    # Storage keys never contain the client-supplied name.
    name = uuid4().hex + IMAGE_SUFFIXES.get(file.content_type, "")
    file_path = target_dir / name
    with file_path.open("xb") as buffer:
        copyfileobj(file.file, buffer, length=64 * 1024)
    return name, str(file_path)
