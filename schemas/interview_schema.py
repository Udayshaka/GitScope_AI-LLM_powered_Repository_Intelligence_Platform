
from pydantic import BaseModel, Field
from typing import List, Literal


class InterviewQuestion(BaseModel):
    question: str = Field(
        description="Technical interview question about the repository"
    )

    answer: str = Field(
        description="Clear and technically accurate answer"
    )

    difficulty: Literal["Beginner", "Intermediate", "Advanced"] = Field(
        description="Difficulty level of the question"
    )

    topic: str = Field(
        description="Topic covered by the question"
    )

    related_files: List[str] = Field(
        description="Repository files related to the question"
    )


class InterviewPreparation(BaseModel):
    project_name: str = Field(
        description="Name of the analyzed project"
    )

    questions: List[InterviewQuestion] = Field(
        description="List of project-specific technical interview questions"
    )
