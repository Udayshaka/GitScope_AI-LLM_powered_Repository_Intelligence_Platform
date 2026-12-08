
from pprint import pprint

from utils.repository_analyzer import analyze_repository

repository_path = "temp/sample_project/sample_project"

# Analyze repository
results = analyze_repository(repository_path)

print("\n========== DIRECTORY TREE ==========\n")

print(results["directory_tree"])


print("\n========== LANGUAGE STATISTICS ==========\n")

pprint(results["language_statistics"])


print("\n========== DEPENDENCY ANALYSIS ==========\n")

pprint(results["dependencies"])


print("\n========== ENTRY POINTS ==========\n")

pprint(results["entry_points"])
