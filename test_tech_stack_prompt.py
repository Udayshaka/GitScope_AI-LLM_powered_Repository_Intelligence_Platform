
from prompts.tech_stack_prompt import (
    create_tech_stack_prompt
)

prompt = create_tech_stack_prompt()

formatted_prompt = prompt.format(
    language_statistics="""
    Python: 12 files
    JavaScript: 3 files
    """,

    dependencies="""
    streamlit
    pandas
    scikit-learn
    """,

    entry_points=["app.py", "main.py"],

    selected_files="""
    app.py imports Streamlit, Pandas and Scikit-learn.
    The application uses Streamlit for its interface.
    """
)

print(formatted_prompt)
print("\nTechnology stack prompt created successfully!")
