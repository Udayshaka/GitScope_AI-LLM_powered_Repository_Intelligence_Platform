
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.summary_schema import ProjectSummary


# Initialize the Pydantic output parser
summary_parser = PydanticOutputParser(
    pydantic_object=ProjectSummary
)


# Define the system and human messages
summary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced software engineer.

        Analyze the provided software repository and generate
        an accurate technical project summary.

        Follow these rules:
        1. Use only the information provided.
        2. Do not invent features or technologies.
        3. Clearly explain the project's purpose.
        4. Identify the main features.
        5. If information is unavailable, mention that it cannot be determined.
        6. Return the response in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following repository information:

        Repository Analysis:
        {repository_analysis}

        Selected Source Code:
        {selected_files}

        Generate the project summary.
        """
    )
])


# Function to prepare the prompt
def create_summary_prompt():
    return summary_prompt.partial(
        format_instructions=summary_parser.get_format_instructions()
    )
