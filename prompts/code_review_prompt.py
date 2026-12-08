
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.analysis_schema import CodeReview


# Initialize Pydantic parser
code_review_parser = PydanticOutputParser(
    pydantic_object=CodeReview
)


# Create reusable code review prompt
code_review_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced senior software engineer
        responsible for reviewing code quality.

        Review the provided source code and identify
        strengths, potential issues and improvements.

        Follow these rules:

        1. Analyze only the provided source code.
        2. Identify good coding practices.
        3. Identify potential bugs and maintainability issues.
        4. Look for code duplication and poor error handling.
        5. Suggest practical and specific improvements.
        6. Do not invent bugs or problems.
        7. Every finding must be supported by actual code evidence.
        8. Distinguish confirmed issues from possible concerns.
        9. Do not claim that the entire repository was reviewed
           if only selected files were provided.
        10. Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Review the following repository source code.

        Repository Overview:
        {repository_analysis}

        Selected Source Code:
        {selected_files}

        Perform a code quality review.
        """
    )
])


# Function to prepare the prompt
def create_code_review_prompt():
    return code_review_prompt.partial(
        format_instructions=code_review_parser.get_format_instructions()
    )
