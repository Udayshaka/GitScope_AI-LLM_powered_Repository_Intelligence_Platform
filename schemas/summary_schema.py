
from pydantic import BaseModel, Field
from typing import List


class ProjectSummary(BaseModel):

    project_name: str = Field(
        description="Name of the software project"
    )

    project_purpose: str = Field(
        description="Main purpose of the project"
    )

    project_overview: str = Field(
        description="Detailed overview of the project"
    )

    key_features: List[str] = Field(
        description="Important features implemented in the project"
    )

    target_users: List[str] = Field(
        description="Intended users of the project"
    )

    project_type: str = Field(
        description="Category of the project, such as web application, API, ML application"
    )
