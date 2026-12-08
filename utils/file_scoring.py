
from pathlib import Path

# File importance scores

README_FILES = {
    "readme.md",
    "readme.txt",
    "readme"
}

DEPENDENCY_FILES = {
    "requirements.txt",
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "package.json",
    "pom.xml",
    "build.gradle",
    "cargo.toml",
    "gemfile",
    "go.mod"
}

CONFIG_FILES = {
    "config.py",
    "settings.py",
    ".gitignore",
    "dockerfile",
    "docker-compose.yml",
    "tsconfig.json",
    "webpack.config.js",
    "vite.config.js"
}

ENTRY_FILES = {
    "app.py",
    "main.py",
    "run.py",
    "server.py",
    "index.js",
    "index.ts",
    "main.js",
    "main.ts",
    "manage.py"
}


def calculate_file_score(file_path, repository_path):

    path = Path(file_path)

    filename = path.name.lower()

    # Calculate relative path
    relative_path = path.relative_to(
        Path(repository_path)
    )

    parts = [part.lower() for part in relative_path.parts]

    # 1. README files
    if filename in README_FILES:
        score = 100

    # 2. Dependency files
    elif filename in DEPENDENCY_FILES:
        score = 90

    # 3. Configuration files
    elif filename in CONFIG_FILES:
        score = 80

    # 4. Entry-point files
    elif filename in ENTRY_FILES:
        score = 75

    # 5. Test files
    elif (
        filename.startswith("test_")
        or filename.endswith("_test.py")
        or "tests" in parts
    ):
        score = 30

    # 6. Core source directories
    elif any(
        directory in parts
        for directory in [
            "src",
            "app",
            "core",
            "services",
            "models",
            "utils",
            "lib"
        ]
    ):
        score = 60

    # 7. Other eligible files
    else:
        score = 20

    return score


def rank_files(files, repository_path):

    scored_files = []

    for file_path in files:

        score = calculate_file_score(
            file_path,
            repository_path
        )

        scored_files.append({
            "path": str(file_path),
            "score": score
        })

    # Sort files by importance
    scored_files.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scored_files
