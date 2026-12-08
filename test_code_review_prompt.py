
from prompts.code_review_prompt import (
    create_code_review_prompt
)

prompt = create_code_review_prompt()

formatted_prompt = prompt.format(
    repository_analysis="""
    Project: Student Management System
    Language: Python
    Entry Point: app.py
    """,

    selected_files="""
    File: app.py

    students = []

    def add_student(name):
        students.append(name)

    def display_students():
        for student in students:
            print(student)
    """
)

print(formatted_prompt)
print("\nCode review prompt created successfully!")
