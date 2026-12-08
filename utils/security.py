
import os
import zipfile
import stat
from pathlib import PurePosixPath

# Security limits
MAX_UPLOAD_SIZE = 50 * 1024 * 1024       # 50 MB
MAX_EXTRACTED_SIZE = 200 * 1024 * 1024   # 200 MB
MAX_FILES = 5000
MAX_COMPRESSION_RATIO = 100


def validate_zip(zip_path):

    # 1. Check whether file exists
    if not os.path.exists(zip_path):
        raise FileNotFoundError("ZIP file not found")

    # 2. Check uploaded file size
    file_size = os.path.getsize(zip_path)

    if file_size > MAX_UPLOAD_SIZE:
        raise ValueError("ZIP file exceeds 50 MB limit")

    # 3. Check whether it is a valid ZIP
    if not zipfile.is_zipfile(zip_path):
        raise ValueError("Invalid or corrupted ZIP file")

    # 4. Inspect ZIP contents
    with zipfile.ZipFile(zip_path, "r") as archive:

        files = archive.infolist()

        # Check file count
        if len(files) > MAX_FILES:
            raise ValueError("Too many files in ZIP archive")

        total_size = 0

        for file in files:

            filename = file.filename

            # 5. Prevent path traversal (ZIP Slip)
            normalized = filename.replace("\\", "/")
            path = PurePosixPath(normalized)

            if (
                path.is_absolute()
                or ".." in path.parts
                or "\x00" in filename
                or (path.parts and ":" in path.parts[0])
            ):
                raise ValueError(
                    f"Unsafe file path detected: {filename}"
                )

            # 6. Reject symbolic links
            mode = file.external_attr >> 16

            if stat.S_ISLNK(mode):
                raise ValueError(
                    f"Symbolic links are not allowed: {filename}"
                )

            # 7. Check extracted size
            total_size += file.file_size

            if total_size > MAX_EXTRACTED_SIZE:
                raise ValueError(
                    "Extracted content exceeds 200 MB limit"
                )

            # 8. Check suspicious compression ratio
            if file.file_size > 0 and file.compress_size == 0:
                raise ValueError("Suspicious ZIP compression detected")

            if file.compress_size > 0:
                ratio = file.file_size / file.compress_size

                if ratio > MAX_COMPRESSION_RATIO:
                    raise ValueError(
                        "Suspicious compression ratio detected"
                    )

    return True
