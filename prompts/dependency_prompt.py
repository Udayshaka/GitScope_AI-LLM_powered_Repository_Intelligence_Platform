
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.analysis_schema import DependencyAnalysis


# Initialize Pydantic parser
dependency_parser = PydanticOutputParser(
    pydantic_object=DependencyAnalysis
)


# Create reusable dependency prompt
dependency_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert software dependency analyst.

        Analyze the dependency information provided
        from a software repository.

        Follow these rules:

        1. Identify the dependency manifest file.
        2. List the dependencies found in the manifest.
        3. Explain the likely purpose of each dependency using available evidence.
        4. Identify possible maintenance concerns.
        5. Do not invent dependencies.
        6. Do not claim that a dependency has a security vulnerability without verified security data.
        7. Do not assume a package is outdated without version and current release information.
        8. Clearly distinguish observations from confirmed facts.
        9. Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following dependency information.

        Repository Dependencies:
        {dependencies}

        Dependency Manifest Content:
        {manifest_content}

        Related Source Code:
        {selected_files}

        Generate the dependency analysis.
        """
    )
])


# Function to prepare the prompt
def create_dependency_prompt():
    return dependency_prompt.partial(
        format_instructions=dependency_parser.get_format_instructions()
    )
