
from schemas.interview_schema import (
    InterviewQuestion,
    InterviewPreparation
)

question1 = InterviewQuestion(
    question="Why is Streamlit used in this project?",
    answer="Streamlit is used to build an interactive web interface using Python.",
    difficulty="Beginner",
    topic="Frameworks",
    related_files=["app.py"]
)

question2 = InterviewQuestion(
    question="How does the application handle missing values?",
    answer="The application uses data preprocessing techniques to handle missing values.",
    difficulty="Intermediate",
    topic="Data Preprocessing",
    related_files=["preprocessing.py"]
)

interview = InterviewPreparation(
    project_name="House Price Prediction",
    questions=[question1, question2]
)

print(interview.model_dump_json(indent=4))
