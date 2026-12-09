# GitScope AI – LLM-Powered Repository Intelligence Platform

GitScope AI is an AI-powered application that analyzes software repositories and generates structured technical insights. Simply upload a project as a ZIP file to understand its purpose, technologies, dependencies, architecture, and code quality.

The platform combines Python-based repository analysis with Large Language Models (LLMs) to help developers understand unfamiliar codebases more efficiently.

## Key Features

- **ZIP Repository Upload:** Upload and analyze software projects securely.
- **Project Summary:** Understand the project's purpose, overview, and key features.
- **Technology Stack Detection:** Identify programming languages, frameworks, and technologies.
- **Dependency Analysis:** Analyze project dependencies and package information.
- **Architecture Analysis:** Understand the repository structure and application architecture.
- **AI Code Review:** Generate code quality observations and improvement suggestions.
- **Interview Preparation:** Generate technical interview questions and answers based on the uploaded project.
- **Smart File Selection:** Prioritize important source files while managing token limits.
- **Report Export:** Download analysis reports in PDF and JSON formats.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Groq API (GPT-OSS 120B) |
| LLM Framework | LangChain |
| Prompt Engineering | ChatPromptTemplate |
| Output Validation | Pydantic Output Parser |
| Token Management | tiktoken |
| PDF Generation | ReportLab |

## How It Works

1. Upload a software project as a ZIP file.
2. GitScope AI securely extracts and validates the repository.
3. Python analyzes the directory structure, languages, dependencies, and entry points.
4. Important source files are selected based on priority and token budget.
5. LangChain prompt templates send the relevant project context to the Groq LLM.
6. Pydantic validates and structures the generated responses.
7. View the analysis and download the final report.

## Project Architecture

```text
GitScope-AI/
│
├── app.py
├── config.py
├── requirements.txt
│
├── prompts/
│   ├── summary_prompt.py
│   ├── tech_stack_prompt.py
│   ├── dependency_prompt.py
│   ├── architecture_prompt.py
│   ├── code_review_prompt.py
│   └── interview_prompt.py
│
├── schemas/
│   ├── summary_schema.py
│   ├── analysis_schema.py
│   └── interview_schema.py
│
├── services/
│   └── llm_service.py
│
└── utils/
    ├── security.py
    ├── zip_handler.py
    ├── file_filter.py
    ├── file_scoring.py
    ├── token_manager.py
    └── repository_analyzer.py
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Udayshaka/GitScope_AI-LLM_powered_Repository_Intelligence_Platform.git

cd GitScope_AI-LLM_powered_Repository_Intelligence_Platform
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

Activate it:

```bash
# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your API key from [Groq Console](https://console.groq.com/).

**5. Run the application**

```bash
streamlit run app.py
```

## Important Notes

- No Retrieval-Augmented Generation (RAG), vector database, or embeddings are used.
- Repository analysis combines deterministic Python processing with LLM-based insights.
- API keys and sensitive credentials should never be uploaded to GitHub.
- LLM analysis depends on the available API rate limits and token capacity.

## Live Demo

[Open GitScope AI](https://gitscopeai-llmpoweredrepositoryintelligenceplatform.streamlit.app/)

## Author

**Shaka Uday**

B.Tech – Computer Science and Engineering (AI & ML)

[GitHub](https://github.com/Udayshaka)

---

*GitScope AI – Understand any codebase with AI.*