
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.analysis_schema import ArchitectureAnalysis


# Initialize Pydantic parser
architecture_parser = PydanticOutputParser(
    pydantic_object=ArchitectureAnalysis
)


# Create reusable architecture prompt
architecture_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a senior software architect.

        Analyze the provided repository structure and source code
        to explain the software architecture.

        Follow these rules:

        1. Identify the architecture style only when evidence
           supports it.
        2. Identify important modules, files and components.
        3. Explain the responsibility of each component.
        4. Explain how data flows through the application.
        5. Use actual file paths as supporting evidence.
        6. Do not assume that files interact unless the code
           supports that conclusion.
        7. Do not invent missing components or functionality.
        8. If architecture details are unclear, mention them
           under uncertainties.
        9. Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following repository.

        Directory Structure:
        {directory_tree}

        Entry Points:
        {entry_points}

        Repository Analysis:
        {repository_analysis}

        Selected Source Code:
        {selected_files}

        Explain the software architecture.
        """
    )
])


# Function to prepare the prompt
def create_architecture_prompt():
    return architecture_prompt.partial(
        format_instructions=architecture_parser.get_format_instructions()
    )
