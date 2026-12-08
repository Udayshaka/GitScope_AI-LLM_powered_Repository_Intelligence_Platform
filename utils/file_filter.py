
import os
from pathlib import Path

# Directories that should be excluded
EXCLUDED_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    "venv",
    ".venv",
    "env",
    ".env",
    "site-packages",
    "dist",
    "build",
    "target",
    ".next",
    ".pytest_cache",
    ".mypy_cache",
    ".idea",
    ".vscode",
    "coverage",
    "vendor"
}

# Binary and media file extensions
EXCLUDED_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".svg",
    ".mp4", ".mov", ".avi", ".mp3", ".wav",
    ".pdf", ".zip", ".rar", ".7z",
    ".exe", ".dll", ".so", ".dylib",
    ".pyc", ".class", ".o",
    ".db", ".sqlite", ".sqlite3",
    ".woff", ".woff2", ".ttf",
    ".ico", ".bin",".csv",".xlsx",".pkl",".keras",".pt",".ipynb",".h5",".ckpt",".pb",".tflite",".onnx",".pbtxt"
}

# Files that are not useful for source analysis
EXCLUDED_FILES = {
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "poetry.lock",
    "pipfile.lock",
    "uv.lock",
    "composer.lock",
    "gemfile.lock",
    "cargo.lock",
    ".ds_store"
}


def is_sensitive_file(filename):

    name = filename.lower()

    # Environment files
    if name == ".env" or name.startswith(".env."):
        return True

    # Secret and credential files
    sensitive_patterns = [
        "secret",
        "credential",
        "password",
        "private_key",
        "id_rsa",
        "token"
    ]

    if any(pattern in name for pattern in sensitive_patterns):
        return True

    return False


def is_valid_file(file_path):

    path = Path(file_path)

    filename = path.name.lower()

    # Exclude sensitive files
    if is_sensitive_file(filename):
        return False

    # Exclude unnecessary files
    if filename in EXCLUDED_FILES:
        return False

    # Exclude binary and media files
    if path.suffix.lower() in EXCLUDED_EXTENSIONS:
        return False

    return True


def collect_candidate_files(repository_path):

    repository_path = Path(repository_path)

    if not repository_path.exists() or not repository_path.is_dir():
        raise ValueError("Invalid repository directory")

    candidate_files = []

    for root, dirs, files in os.walk(repository_path):

        # Remove excluded directories from traversal
        dirs[:] = [
            directory for directory in dirs
            if directory.lower() not in EXCLUDED_DIRS
        ]

        for filename in files:

            file_path = Path(root) / filename

            if is_valid_file(file_path):

                candidate_files.append(file_path)

    return candidate_files
