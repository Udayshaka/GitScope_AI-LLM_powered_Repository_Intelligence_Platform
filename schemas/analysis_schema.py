
from pydantic import BaseModel, Field
from typing import List


class TechnologyStack(BaseModel):
    programming_languages: List[str] = Field(
        description="Programming languages found in the repository"
    )
    frameworks: List[str] = Field(
        description="Frameworks used in the project"
    )
    libraries: List[str] = Field(
        description="Libraries used in the project"
    )
    tools: List[str] = Field(
        description="Development and deployment tools"
    )
    evidence: List[str] = Field(
        description="Files or code references supporting the findings"
    )


class DependencyAnalysis(BaseModel):
    manifest_file: str = Field(
        description="Dependency manifest file being analyzed"
    )
    dependencies: List[str] = Field(
        description="Dependencies identified in the manifest"
    )
    purpose: str = Field(
        description="What the dependencies are used for"
    )
    observations: List[str] = Field(
        description="Potential maintenance or configuration concerns"
    )


class ArchitectureComponent(BaseModel):
    name: str = Field(
        description="Name of the component or module"
    )
    responsibility: str = Field(
        description="What the component does"
    )
    evidence: str = Field(
        description="Repository file or code supporting this explanation"
    )


class ArchitectureAnalysis(BaseModel):
    architecture_style: str = Field(
        description="Identified architecture style, if supported by evidence"
    )
    components: List[ArchitectureComponent] = Field(
        description="Major components and their responsibilities"
    )
    data_flow: List[str] = Field(
        description="How data moves through the application"
    )
    uncertainties: List[str] = Field(
        description="Architectural details that cannot be confirmed"
    )


class CodeReview(BaseModel):
    strengths: List[str] = Field(
        description="Good practices identified in the code"
    )
    potential_issues: List[str] = Field(
        description="Potential code quality or maintainability issues"
    )
    improvement_recommendations: List[str] = Field(
        description="Practical suggestions for improving the code"
    )
    evidence: List[str] = Field(
        description="File paths or code references supporting the review"
    )
