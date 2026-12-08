
from langchain_groq import ChatGroq

from config import GROQ_API_KEY, GROQ_MODEL

from prompts.summary_prompt import (
    create_summary_prompt,
    summary_parser
)

from prompts.tech_stack_prompt import (
    create_tech_stack_prompt,
    tech_stack_parser
)

from prompts.dependency_prompt import (
    create_dependency_prompt,
    dependency_parser
)

from prompts.architecture_prompt import (
    create_architecture_prompt,
    architecture_parser
)

from prompts.code_review_prompt import (
    create_code_review_prompt,
    code_review_parser
)

from prompts.interview_prompt import (
    create_interview_prompt,
    interview_parser
)


class LLMService:

    def __init__(self):

        self.llm = ChatGroq(
            model=GROQ_MODEL,
            api_key=GROQ_API_KEY,
            temperature=0
        )

    def run_analysis(self, prompt, parser, input_data):

        try:
            chain = prompt | self.llm | parser

            result = chain.invoke(input_data)

            return result

        except Exception as e:
            raise RuntimeError(
                f"LLM analysis failed: {str(e)}"
            ) from e

    # 1. Project Summary
    def analyze_summary(self, input_data):

        return self.run_analysis(
            create_summary_prompt(),
            summary_parser,
            input_data
        )

    # 2. Technology Stack
    def analyze_tech_stack(self, input_data):

        return self.run_analysis(
            create_tech_stack_prompt(),
            tech_stack_parser,
            input_data
        )

    # 3. Dependency Analysis
    def analyze_dependencies(self, input_data):

        return self.run_analysis(
            create_dependency_prompt(),
            dependency_parser,
            input_data
        )

    # 4. Architecture Analysis
    def analyze_architecture(self, input_data):

        return self.run_analysis(
            create_architecture_prompt(),
            architecture_parser,
            input_data
        )

    # 5. Code Review
    def analyze_code_review(self, input_data):

        return self.run_analysis(
            create_code_review_prompt(),
            code_review_parser,
            input_data
        )

    # 6. Interview Preparation
    def generate_interview_questions(self, input_data):

        return self.run_analysis(
            create_interview_prompt(),
            interview_parser,
            input_data
        )
