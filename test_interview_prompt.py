
from prompts.interview_prompt import (
    create_interview_prompt
)

prompt = create_interview_prompt()

formatted_prompt = prompt.format(
    project_summary="""
    House Price Prediction is a machine learning
    application that predicts house prices.
    """,

    technology_stack="""
    Python, Streamlit, Pandas, Scikit-learn
    """,

    architecture_analysis="""
    app.py handles the user interface.
    The prediction module loads the trained model.
    """,

    selected_files="""
    File: app.py

    import streamlit as st

    st.title("House Price Prediction")
    """
)

print(formatted_prompt)
print("\nInterview prompt created successfully!")
