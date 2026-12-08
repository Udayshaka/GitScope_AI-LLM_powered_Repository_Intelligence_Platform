
from utils.file_filter import collect_candidate_files
from utils.file_scoring import rank_files

repository_path = "temp/sample_project/sample_project"

# Collect eligible files
files = collect_candidate_files(repository_path)

# Rank files
ranked_files = rank_files(
    files,
    repository_path
)

print("\nRanked Repository Files:\n")

for file in ranked_files:

    print(
        file["path"],
        "-> Score:",
        file["score"]
    )
