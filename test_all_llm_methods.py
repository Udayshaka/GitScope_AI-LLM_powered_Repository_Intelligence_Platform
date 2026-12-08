
from services.llm_service import LLMService

service = LLMService()

methods = [
    service.analyze_summary,
    service.analyze_tech_stack,
    service.analyze_dependencies,
    service.analyze_architecture,
    service.analyze_code_review,
    service.generate_interview_questions
]

for method in methods:
    print(method.__name__, "is available")

print("\nAll six LLM analysis methods are ready!")
