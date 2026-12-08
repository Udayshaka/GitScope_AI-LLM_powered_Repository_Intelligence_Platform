
from utils.file_filter import collect_candidate_files

repository_path = "temp/sample_project/sample_project"

files = collect_candidate_files(repository_path)

print("\nEligible repository files:\n")

for file in files:
    print(file)

print("\nTotal eligible files:", len(files))
