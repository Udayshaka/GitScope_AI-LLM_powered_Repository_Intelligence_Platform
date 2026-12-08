
from services.llm_service import LLMService

from prompts.summary_prompt import (
    create_summary_prompt,
    summary_parser
)


# Initialize LLM service
llm_service = LLMService()

# Prepare prompt
prompt = create_summary_prompt()

# Repository information
input_data = {
    "repository_analysis": """
    Project: Student Management System

    Language: Python

    Entry Point: app.py

    Dependencies: Streamlit
    """,

    "selected_files": """
    File: app.py

    The application allows users to add,
    view and manage student records.

    It uses Streamlit for the user interface.
    """
}


# Execute analysis
result = llm_service.run_analysis(
    prompt,
    summary_parser,
    input_data
)


# Display structured result
print("\nPROJECT SUMMARY\n")

print(result.model_dump_json(indent=4))
