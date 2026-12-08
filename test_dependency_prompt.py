
from prompts.dependency_prompt import (
    create_dependency_prompt
)

prompt = create_dependency_prompt()

formatted_prompt = prompt.format(
    dependencies=[
        "streamlit",
        "pandas",
        "scikit-learn",
        "numpy"
    ],

    manifest_content="""
    streamlit==1.40.0
    pandas==2.2.3
    scikit-learn==1.5.2
    numpy==2.1.3
    """,

    selected_files="""
    app.py imports streamlit and pandas.
    model.py imports scikit-learn.
    """
)

print(formatted_prompt)
print("\nDependency prompt created successfully!")
