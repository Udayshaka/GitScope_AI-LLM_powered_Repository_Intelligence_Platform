
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.analysis_schema import TechnologyStack


# Initialize the Pydantic parser
tech_stack_parser = PydanticOutputParser(
    pydantic_object=TechnologyStack
)


# Create the reusable prompt
tech_stack_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert software technology analyst.

        Analyze the repository and identify its technology stack.

        Follow these rules:
        1. Identify programming languages from repository evidence.
        2. Identify frameworks and libraries from source code
           and dependency files.
        3. Identify development tools only when evidence exists.
        4. Do not confuse libraries with frameworks.
        5. Do not invent technologies.
        6. Include file paths as evidence wherever possible.
        7. If a technology cannot be confirmed, do not claim
           that it is definitely used.
        8. Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following repository information.

        Language Statistics:
        {language_statistics}

        Dependency Information:
        {dependencies}

        Entry Points:
        {entry_points}

        Selected Source Code:
        {selected_files}

        Identify the project's technology stack.
        """
    )
])


# Function to prepare the prompt
def create_tech_stack_prompt():
    return tech_stack_prompt.partial(
        format_instructions=tech_stack_parser.get_format_instructions()
    )
