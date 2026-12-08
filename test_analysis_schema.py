
from schemas.analysis_schema import (
    TechnologyStack,
    DependencyAnalysis,
    ArchitectureComponent,
    ArchitectureAnalysis,
    CodeReview
)

# Test technology stack
tech = TechnologyStack(
    programming_languages=["Python"],
    frameworks=["Streamlit"],
    libraries=["Pandas", "Scikit-learn"],
    tools=["VS Code", "Git"],
    evidence=["app.py", "requirements.txt"]
)

# Test dependency analysis
dependency = DependencyAnalysis(
    manifest_file="requirements.txt",
    dependencies=["streamlit", "pandas", "scikit-learn"],
    purpose="Used for the application interface and machine learning.",
    observations=["Check dependency versions regularly."]
)

# Test architecture analysis
architecture = ArchitectureAnalysis(
    architecture_style="Modular application",
    components=[
        ArchitectureComponent(
            name="app.py",
            responsibility="Handles the user interface.",
            evidence="app.py"
        )
    ],
    data_flow=["User uploads data", "Application processes data"],
    uncertainties=[]
)

# Test code review
review = CodeReview(
    strengths=["Modular code structure"],
    potential_issues=["Limited error handling"],
    improvement_recommendations=["Add input validation"],
    evidence=["app.py"]
)

print("Technology Stack:")
print(tech.model_dump_json(indent=4))

print("\nDependency Analysis:")
print(dependency.model_dump_json(indent=4))

print("\nArchitecture Analysis:")
print(architecture.model_dump_json(indent=4))

print("\nCode Review:")
print(review.model_dump_json(indent=4))
