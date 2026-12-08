
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from schemas.interview_schema import InterviewPreparation


# Initialize Pydantic parser
interview_parser = PydanticOutputParser(
    pydantic_object=InterviewPreparation
)


# Create reusable interview preparation prompt
interview_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced technical interviewer
        and software engineering mentor.

        Analyze the provided software repository and
        generate project-specific technical interview questions.

        Follow these rules:

        1. Generate questions based on the actual project.
        2. Include beginner, intermediate and advanced questions.
        3. Cover architecture, technologies, dependencies,
           implementation and code-level concepts.
        4. Provide technically accurate and understandable answers.
        5. Avoid generic questions unrelated to the repository.
        6. Do not invent project features or implementation details.
        7. Use actual file paths wherever possible.
        8. Ensure answers are supported by the supplied information.
        9. If a detail cannot be determined, clearly acknowledge it.
        10. Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Generate technical interview questions
        for the following software project.

        Project Summary:
        {project_summary}

        Technology Stack:
        {technology_stack}

        Architecture Analysis:
        {architecture_analysis}

        Selected Source Code:
        {selected_files}

        Generate a balanced set of technical interview
        questions with answers.
        """
    )
])


# Function to prepare the prompt
def create_interview_prompt():
    return interview_prompt.partial(
        format_instructions=interview_parser.get_format_instructions()
    )
