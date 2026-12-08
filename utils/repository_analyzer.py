
import os
import json
import tomllib

from pathlib import Path

from utils.file_filter import EXCLUDED_DIRS


# Programming language mapping
LANGUAGE_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".jsx": "React JSX",
    ".tsx": "React TSX",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
    ".rb": "Ruby",
    ".swift": "Swift",
    ".kt": "Kotlin",
    ".html": "HTML",
    ".css": "CSS",
    ".sql": "SQL",
    ".ipynb": "Jupyter Notebook",
    ".r": "R"
}


# ------------------------------------------------
# 1. DIRECTORY TREE GENERATION
# ------------------------------------------------

def generate_directory_tree(repository_path):

    repository_path = Path(repository_path)

    if not repository_path.is_dir():
        raise ValueError("Invalid repository directory")

    tree = []

    for root, dirs, files in os.walk(repository_path):

        dirs[:] = sorted(
            directory for directory in dirs
            if directory.lower() not in EXCLUDED_DIRS
        )

        relative_root = Path(root).relative_to(repository_path)

        depth = len(relative_root.parts)

        indent = "    " * depth

        folder_name = (
            repository_path.name
            if depth == 0
            else Path(root).name
        )

        tree.append(f"{indent}{folder_name}/")

        for filename in sorted(files):

            tree.append(
                f"{indent}    {filename}"
            )

    return "\n".join(tree)


# ------------------------------------------------
# 2. LANGUAGE STATISTICS
# ------------------------------------------------

def calculate_language_statistics(repository_path):

    repository_path = Path(repository_path)

    language_counts = {}

    total_files = 0

    for root, dirs, files in os.walk(repository_path):

        dirs[:] = [
            directory for directory in dirs
            if directory.lower() not in EXCLUDED_DIRS
        ]

        for filename in files:

            extension = Path(filename).suffix.lower()

            language = LANGUAGE_MAP.get(extension)

            if language:

                language_counts[language] = (
                    language_counts.get(language, 0) + 1
                )

                total_files += 1

    return {
        "language_counts": language_counts,
        "total_source_files": total_files
    }


# ------------------------------------------------
# 3. DEPENDENCY ANALYSIS
# ------------------------------------------------

def parse_requirements(file_path):

    dependencies = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if (
                not line
                or line.startswith("#")
                or line.startswith("-")
                or line.startswith(("http://", "https://"))
            ):
                continue

            dependencies.append(line)

    return dependencies


def parse_package_json(file_path):

    with open(file_path, "r", encoding="utf-8") as file:

        data = json.load(file)

    dependencies = {}

    dependencies.update(data.get("dependencies", {}))

    dependencies.update(
        data.get("devDependencies", {})
    )

    return dependencies


def parse_pyproject(file_path):

    with open(file_path, "rb") as file:

        data = tomllib.load(file)

    dependencies = []

    project = data.get("project", {})

    dependencies.extend(
        project.get("dependencies", [])
    )

    optional = project.get("optional-dependencies", {})

    for group in optional.values():
        dependencies.extend(group)

    # Support Poetry dependency format
    poetry = data.get("tool", {}).get("poetry", {})

    poetry_dependencies = poetry.get("dependencies", {})

    for name, version in poetry_dependencies.items():

        if name.lower() != "python":

            dependencies.append(
                f"{name}: {version}"
            )

    return dependencies


def parse_go_mod(file_path):

    dependencies = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if line.startswith("require "):

                parts = line.split()

                if len(parts) >= 3:
                    dependencies.append(
                        f"{parts[1]} {parts[2]}"
                    )

            elif line and not line.startswith("//"):

                parts = line.split()

                if len(parts) >= 2 and parts[1].startswith("v"):
                    dependencies.append(
                        f"{parts[0]} {parts[1]}"
                    )

    return dependencies


def parse_cargo_toml(file_path):

    with open(file_path, "rb") as file:

        data = tomllib.load(file)

    dependencies = {}

    for section in [
        "dependencies",
        "dev-dependencies",
        "build-dependencies"
    ]:

        dependencies.update(
            data.get(section, {})
        )

    return dependencies


def analyze_dependencies(repository_path):

    repository_path = Path(repository_path)

    results = {}

    for root, dirs, files in os.walk(repository_path):

        dirs[:] = [
            directory for directory in dirs
            if directory.lower() not in EXCLUDED_DIRS
        ]

        for filename in files:

            file_path = Path(root) / filename

            try:

                if filename == "requirements.txt":

                    results[str(file_path)] = (
                        parse_requirements(file_path)
                    )

                elif filename == "package.json":

                    results[str(file_path)] = (
                        parse_package_json(file_path)
                    )

                elif filename == "pyproject.toml":

                    results[str(file_path)] = (
                        parse_pyproject(file_path)
                    )

                elif filename == "go.mod":

                    results[str(file_path)] = (
                        parse_go_mod(file_path)
                    )

                elif filename == "Cargo.toml":

                    results[str(file_path)] = (
                        parse_cargo_toml(file_path)
                    )

            except (OSError, ValueError, json.JSONDecodeError,
                    tomllib.TOMLDecodeError) as error:

                results[str(file_path)] = {
                    "error": str(error)
                }

    return results


# ------------------------------------------------
# 4. ENTRY POINT DETECTION
# ------------------------------------------------

ENTRY_POINT_FILES = {
    "app.py",
    "main.py",
    "run.py",
    "server.py",
    "manage.py",
    "index.js",
    "index.ts",
    "main.js",
    "main.ts",
    "index.html"
}


def detect_entry_points(repository_path):

    repository_path = Path(repository_path)

    entry_points = []

    for root, dirs, files in os.walk(repository_path):

        dirs[:] = [
            directory for directory in dirs
            if directory.lower() not in EXCLUDED_DIRS
        ]

        for filename in files:

            if filename.lower() in ENTRY_POINT_FILES:

                entry_points.append(
                    str(Path(root) / filename)
                )

    return entry_points


# ------------------------------------------------
# 5. COMPLETE REPOSITORY ANALYSIS
# ------------------------------------------------

def analyze_repository(repository_path):

    return {

        "directory_tree": generate_directory_tree(
            repository_path
        ),

        "language_statistics": calculate_language_statistics(
            repository_path
        ),

        "dependencies": analyze_dependencies(
            repository_path
        ),

        "entry_points": detect_entry_points(
            repository_path
        )

    }
