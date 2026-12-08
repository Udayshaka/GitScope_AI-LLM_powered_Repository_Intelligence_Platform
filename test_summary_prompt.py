
from prompts.summary_prompt import (
    create_summary_prompt,
    summary_parser
)

prompt = create_summary_prompt()

formatted_prompt = prompt.format(
    repository_analysis="""
    Project: House Price Prediction
    Languages: Python
    Entry Points: app.py
    Dependencies: Streamlit, Pandas, Scikit-learn
    """,

    selected_files="""
    File: app.py

    The application predicts house prices using
    a trained machine learning model and provides
    an interactive Streamlit interface.
    """
)

print(formatted_prompt)
print("\nPrompt created successfully!")
