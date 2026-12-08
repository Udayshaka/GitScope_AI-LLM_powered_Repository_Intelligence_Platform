
import zipfile
import os

from utils.security import validate_zip

# Create a sample ZIP
with zipfile.ZipFile("sample.zip", "w") as zip_file:

    zip_file.writestr(
        "app.py",
        "print('Hello GitScope AI')"
    )

    zip_file.writestr(
        "README.md",
        "This is a sample repository"
    )

# Test validation
try:
    result = validate_zip("sample.zip")

    print("ZIP validation successful!")
    print(result)

except Exception as e:
    print("Validation failed:", e)
