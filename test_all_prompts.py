
from prompts.summary_prompt import create_summary_prompt
from prompts.tech_stack_prompt import create_tech_stack_prompt
from prompts.dependency_prompt import create_dependency_prompt
from prompts.architecture_prompt import create_architecture_prompt
from prompts.code_review_prompt import create_code_review_prompt
from prompts.interview_prompt import create_interview_prompt


# 1. Summary Prompt
summary = create_summary_prompt()
summary.format(
    repository_analysis="Python project using Streamlit.",
    selected_files="app.py contains the application code."
)


# 2. Technology Stack Prompt
tech_stack = create_tech_stack_prompt()
tech_stack.format(
    language_statistics="Python: 5 files",
    dependencies=["streamlit", "pandas"],
    entry_points=["app.py"],
    selected_files="app.py imports streamlit and pandas."
)


# 3. Dependency Prompt
dependency = create_dependency_prompt()
dependency.format(
    dependencies=["streamlit", "pandas"],
    manifest_content="streamlit\npandas",
    selected_files="app.py imports streamlit and pandas."
)


# 4. Architecture Prompt
architecture = create_architecture_prompt()
architecture.format(
    directory_tree="project/\n  app.py\n  utils/",
    entry_points=["app.py"],
    repository_analysis="Python application.",
    selected_files="app.py contains the main application."
)


# 5. Code Review Prompt
code_review = create_code_review_prompt()
code_review.format(
    repository_analysis="Python application.",
    selected_files="def add(a, b):\n    return a + b"
)


# 6. Interview Prompt
interview = create_interview_prompt()
interview.format(
    project_summary="A Python application.",
    technology_stack="Python, Streamlit",
    architecture_analysis="app.py handles the interface.",
    selected_files="app.py contains the application code."
)


print("All six prompts formatted successfully!")
