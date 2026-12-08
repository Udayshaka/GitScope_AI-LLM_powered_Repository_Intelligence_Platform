
import zipfile
import os

from utils.zip_handler import extract_zip

# Create sample repository ZIP
with zipfile.ZipFile("sample_project.zip", "w") as archive:

    archive.writestr(
        "sample_project/app.py",
        "print('Hello GitScope AI')"
    )

    archive.writestr(
        "sample_project/README.md",
        "# Sample Project"
    )

    archive.writestr(
        "sample_project/requirements.txt",
        "streamlit\npandas"
    )

    archive.writestr(
        "sample_project/utils/helper.py",
        "def greet():\n    return 'Hello'"
    )


# Extract ZIP
try:

    result = extract_zip(
        "sample_project.zip",
        "temp/sample_project"
    )

    print("\nExtraction successful!")
    print(result)

    print("\nExtracted files:")

    for root, dirs, files in os.walk("temp/sample_project"):

        for file in files:
            print(os.path.join(root, file))

except Exception as e:

    print("Extraction failed:", e)
