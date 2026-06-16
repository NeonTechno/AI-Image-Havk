import os
import uuid
import aiofiles
from pathlib import Path
from app.utils.config import settings

UPLOAD_DIR = Path(settings.UPLOAD_DIR)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

async def save_upload_file(upload_file) -> str:
    """
    Save uploaded file to disk and return the file path.
    """
    try:
        # Generate unique filename
        file_extension = os.path.splitext(upload_file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = UPLOAD_DIR / unique_filename

        # Save file
        async with aiofiles.open(file_path, 'wb') as out_file:
            content = await upload_file.read()
            await out_file.write(content)

        return str(file_path)
    except Exception as e:
        raise Exception(f"Failed to save uploaded file: {str(e)}")

def validate_image_file(filename: str) -> bool:
    """
    Validate if the file is an allowed image type.
    """
    allowed_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff'}
    return Path(filename).suffix.lower() in allowed_extensions

def get_file_size(file_path: str) -> int:
    """
    Get file size in bytes.
    """
    return os.path.getsize(file_path)