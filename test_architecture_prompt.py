
from prompts.architecture_prompt import (
    create_architecture_prompt
)

prompt = create_architecture_prompt()

formatted_prompt = prompt.format(
    directory_tree="""
    project/
    ├── app.py
    ├── services/
    │   └── prediction.py
    ├── utils/
    │   └── preprocessing.py
    └── models/
        └── model.pkl
    """,

    entry_points=["app.py"],

    repository_analysis="""
    Python project.
    Main entry point: app.py.
    Contains services, utilities and model files.
    """,

    selected_files="""
    app.py calls preprocessing.py and prediction.py.
    prediction.py loads the trained model.
    preprocessing.py cleans input data.
    """
)

print(formatted_prompt)
print("\nArchitecture prompt created successfully!")
