
from utils.file_filter import collect_candidate_files
from utils.file_scoring import rank_files
from utils.token_manager import select_files_within_budget

repository_path = "temp/sample_project/sample_project"

# Step 1: Collect eligible files
files = collect_candidate_files(repository_path)

# Step 2: Rank files
ranked_files = rank_files(
    files,
    repository_path
)

# Step 3: Select files within token budget
result = select_files_within_budget(
    ranked_files,
    token_budget=8000
)

# Display results
print("\nSelected Repository Files:\n")

for file in result["selected_files"]:

    print("File:", file["path"])
    print("Score:", file["score"])
    print("Tokens:", file["tokens"])
    print("Truncated:", file["truncated"])
    print("-" * 40)

print("\nToken Statistics")

print("Total tokens:", result["total_tokens"])
print("Token budget:", result["token_budget"])
print("Remaining tokens:", result["remaining_tokens"])
