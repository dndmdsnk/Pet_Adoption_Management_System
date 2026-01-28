import os
import shutil
import uuid


def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)


def copy_pet_image(src_path: str, dest_dir: str) -> str:
    """
    Copies image to dest_dir with a unique name.
    Returns the new file path.
    """
    ensure_dir(dest_dir)

    ext = os.path.splitext(src_path)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".bmp", ".webp"):
        raise ValueError("Unsupported image type. Use JPG/PNG/BMP/WEBP.")

    new_name = f"{uuid.uuid4().hex}{ext}"
    dest_path = os.path.join(dest_dir, new_name)

    shutil.copy2(src_path, dest_path)
    return dest_path
