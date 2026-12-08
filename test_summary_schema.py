
from schemas.summary_schema import ProjectSummary

summary = ProjectSummary(
    project_name="House Price Prediction",
    project_purpose="Predict house prices using ML.",
    project_overview="An ML application for house price prediction.",
    key_features=[
        "Price prediction",
        "Streamlit interface",
        "Data preprocessing"
    ],
    target_users=[
        "Home buyers",
        "Real estate professionals"
    ],
    project_type="Machine Learning Application"
)

print(summary)

print("\nJSON OUTPUT:\n")

print(summary.model_dump_json(indent=4))
