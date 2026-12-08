
import os
import zipfile
import shutil
import stat

from pathlib import Path, PurePosixPath

from utils.security import (
    validate_zip,
    MAX_EXTRACTED_SIZE,
    MAX_FILES
)


def extract_zip(zip_path, extract_to):

    # 1. Validate ZIP before extraction
    validate_zip(zip_path)

    destination = Path(extract_to)

    # 2. Prevent using an existing directory or symlink
    if os.path.lexists(destination):
        if destination.is_symlink() or not destination.is_dir():
            raise ValueError("Invalid extraction destination")

        if any(destination.iterdir()):
            raise ValueError("Extraction directory must be empty")
    else:
        destination.mkdir(parents=True, exist_ok=False)

    extracted_size = 0
    extracted_files = 0

    try:

        with zipfile.ZipFile(zip_path, "r") as archive:

            for file in archive.infolist():

                if file.is_dir():
                    continue

                extracted_files += 1

                if extracted_files > MAX_FILES:
                    raise ValueError("Too many files")

                # 3. Normalize and validate file path
                normalized = file.filename.replace("\\", "/")
                relative_path = PurePosixPath(normalized)

                if (
                    relative_path.is_absolute()
                    or ".." in relative_path.parts
                    or "\x00" in file.filename
                    or (relative_path.parts and ":" in relative_path.parts[0])
                ):
                    raise ValueError("Unsafe file path detected")

                # 4. Reject symbolic links and special files
                mode = file.external_attr >> 16
                file_type = stat.S_IFMT(mode)

                if file_type not in (0, stat.S_IFREG):
                    raise ValueError("Unsupported file type")

                # 5. Create destination path
                target_path = destination.joinpath(
                    *relative_path.parts
                )

                # Verify resolved path stays inside destination
                resolved_target = target_path.resolve()
                resolved_root = destination.resolve()

                if not resolved_target.is_relative_to(resolved_root):
                    raise ValueError("Path traversal detected")

                # 6. Create parent directories
                target_path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                # 7. Extract file using streaming
                file_size = 0

                with archive.open(file, "r") as source:

                    with open(target_path, "xb") as target:

                        while True:

                            chunk = source.read(1024 * 1024)

                            if not chunk:
                                break

                            file_size += len(chunk)
                            extracted_size += len(chunk)

                            # Enforce actual extracted size
                            if extracted_size > MAX_EXTRACTED_SIZE:
                                raise ValueError(
                                    "Extraction size limit exceeded"
                                )

                            # Check declared file size
                            if file_size > file.file_size:
                                raise ValueError(
                                    "Unexpected file size"
                                )

                            target.write(chunk)

                if file_size != file.file_size:
                    raise ValueError("Incomplete or corrupted file")

        return {
            "status": "success",
            "extracted_path": str(destination),
            "total_files": extracted_files,
            "total_size": extracted_size
        }

    except Exception:

        # Remove partially extracted files
        shutil.rmtree(destination, ignore_errors=True)

        raise
