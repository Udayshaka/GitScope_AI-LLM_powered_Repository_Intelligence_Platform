
import streamlit as st
import tempfile
import os
import shutil
import json
import time
from io import BytesIO
from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
)

from services.llm_service import LLMService
from utils.token_manager import count_tokens, truncate_content
from utils.zip_handler import extract_zip
from utils.repository_analyzer import analyze_repository
from utils.file_filter import collect_candidate_files
from utils.file_scoring import rank_files
from utils.token_manager import select_files_within_budget


def convert_to_prompt_text(data):
    """Convert analysis results into readable prompt text."""

    if hasattr(data, "model_dump"):
        return data.model_dump_json(indent=2)

    if isinstance(data, (dict, list)):
        return json.dumps(data, indent=2, default=str)

    return str(data)


def prepare_selected_files(files):
    """Convert selected source files into readable text."""

    content = []

    for file in files:
        content.append(
            f"""
            FILE: {file['path']}
            SCORE: {file['score']}

            SOURCE CODE:
            {file['content']}
            """
        )

    return "\n\n".join(content)


def limit_context(text, max_tokens):
    """Limit the text supplied to an LLM prompt."""
    if not isinstance(text, str):
        text = str(text)
    return truncate_content(text, max_tokens)


# Page configuration
st.set_page_config(
    page_title="GitScope AI",
    page_icon="🔍",
    layout="wide"
)


# Application title
st.title("🔍 GitScope AI")

st.subheader(
    "LLM-Powered Repository Intelligence Platform"
)

st.write(
    """
    Upload any software repository as a ZIP file.
    GitScope AI analyzes its structure, technologies,
    dependencies, architecture and code quality.
    """
)

st.divider()


# ZIP upload section
st.header("📁 Upload Your Repository")

uploaded_file = st.file_uploader(
    "Choose a project ZIP file",
    type=["zip"],
    help="Maximum upload size: 50 MB"
)


if uploaded_file is not None:

    st.success("ZIP file uploaded successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("File Name", uploaded_file.name)

    with col2:
        st.metric(
            "File Size",
            f"{uploaded_file.size / (1024 * 1024):.2f} MB"
        )

    if st.button("Extract Repository", type="primary"):

        temp_dir = tempfile.mkdtemp(prefix="gitscope_")

        zip_path = os.path.join(
            temp_dir,
            uploaded_file.name
        )

        extract_path = os.path.join(
            temp_dir,
            "extracted"
        )

        try:

            # Save uploaded ZIP
            with open(zip_path, "wb") as file:
                file.write(uploaded_file.getvalue())

            # Extract using existing security logic
            result = extract_zip(
                zip_path,
                extract_path
            )

            
            if result["status"] == "success":

                st.success("Repository extracted successfully!")

                st.write(
                    f"**Extracted files:** {result['total_files']}"
                )

                st.write(
                    f"**Extracted size:** "
                    f"{result['total_size'] / (1024 * 1024):.4f} MB"
                )

                st.session_state["repository_path"] = result["extracted_path"]
                st.session_state["temp_dir"] = temp_dir

                st.info(
                    "Your repository is ready for analysis."
                )

            else:

                st.error("Repository extraction failed.")

                shutil.rmtree(temp_dir, ignore_errors=True)


        except Exception as e:

            st.error(f"Repository extraction failed: {e}")

            shutil.rmtree(temp_dir, ignore_errors=True)


# Repository Analysis Section

if "repository_path" in st.session_state:

    st.divider()

    st.header("🔬 Repository Analysis")

    if st.button("Analyze Repository", type="primary"):

        repository_path = st.session_state["repository_path"]

        try:

            with st.spinner("Analyzing your repository..."):

                # 1. Analyze repository structure and metadata
                repository_analysis = analyze_repository(
                    repository_path
                )

                # 2. Collect eligible source files
                candidate_files = collect_candidate_files(
                    repository_path
                )

                # 3. Rank files by importance
                ranked_files = rank_files(candidate_files,repository_path)

                # 4. Select files within token budget
                selection = select_files_within_budget(
                ranked_files,
                token_budget=1000
                )

                # Clear AI results from any previously analyzed repository.
                for result_key in (
                    "ai_summary",
                    "ai_technology_stack",
                    "ai_dependency_analysis",
                    "ai_architecture",
                    "ai_code_review",
                    "ai_interview"
                ):
                    st.session_state.pop(result_key, None)

                # Store results in session state
                st.session_state["repository_analysis"] = (
                    repository_analysis
                )

                st.session_state["candidate_files"] = candidate_files

                st.session_state["file_selection"] = selection

            st.success("Repository analysis completed!")

        except Exception as e:

            st.error(f"Repository analysis failed: {e}")


# Display analysis results

if "repository_analysis" in st.session_state:

    analysis = st.session_state["repository_analysis"]
    selection = st.session_state["file_selection"]

    st.subheader("📊 Repository Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Source Files",
            analysis["language_statistics"]["total_source_files"]
        )

    with col2:
        st.metric(
            "Candidate Files",
            len(st.session_state["candidate_files"])
        )

    with col3:
        st.metric(
            "Selected Tokens",
            selection["total_tokens"]
        )

    # Programming languages
    st.subheader("💻 Language Statistics")

    language_stats = analysis["language_statistics"]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Source Files",
            language_stats["total_source_files"]
        )

    with col2:
        st.metric(
            "Languages Detected",
            len(language_stats["language_counts"])
        )

    st.json(language_stats["language_counts"])

    # Dependencies
    st.subheader("📦 Dependencies")

    st.json(analysis["dependencies"])

    # Entry points
    st.subheader("🚀 Entry Points")

    st.write(analysis["entry_points"])

    # Directory structure
    with st.expander("📁 View Repository Directory Tree"):

        st.code(
            analysis["directory_tree"],
            language="text"
        )

    # Selected files
    with st.expander("📄 View Smart File Selection"):

        st.write(
            f"Token Budget: {selection['token_budget']}"
        )

        st.write(
            f"Tokens Used: {selection['total_tokens']}"
        )

        st.write(
            f"Remaining Tokens: {selection['remaining_tokens']}"
        )

        st.write(selection["selected_files"])

st.divider()


# ==========================================
# GROQ LLM ANALYSIS - TWO BATCHES
# ==========================================

GROQ_REQUEST_GAP_SECONDS = 65


def wait_between_batches():
    """Pause once after Batch 1 and before Batch 2."""
    with st.spinner(
        f"Batch 1 is complete. Waiting {GROQ_REQUEST_GAP_SECONDS} seconds before Batch 2..."
    ):
        time.sleep(GROQ_REQUEST_GAP_SECONDS)


def prepare_ai_context():
    """Prepare compact repository context shared by the AI analyses."""
    analysis = st.session_state["repository_analysis"]
    selection = st.session_state["file_selection"]

    selected_files = limit_context(
        prepare_selected_files(selection["selected_files"]),
        500
    )

    repository_analysis = limit_context(
        convert_to_prompt_text(analysis),
        250
    )

    language_statistics = limit_context(
        convert_to_prompt_text(analysis["language_statistics"]),
        100
    )

    dependencies = limit_context(
        convert_to_prompt_text(analysis["dependencies"]),
        150
    )

    entry_points = limit_context(
        convert_to_prompt_text(analysis["entry_points"]),
        50
    )

    directory_tree = limit_context(
        analysis["directory_tree"],
        200
    )

    manifest_names = {
        "requirements.txt", "pyproject.toml", "setup.py", "setup.cfg",
        "package.json", "pom.xml", "build.gradle", "cargo.toml",
        "go.mod", "gemfile"
    }

    manifest_content = "\n\n".join(
        f"FILE: {file['path']}\n{file['content']}"
        for file in selection["selected_files"]
        if file["path"].replace("\\", "/").split("/")[-1].lower()
        in manifest_names
    )
    manifest_content = limit_context(manifest_content, 300)

    return {
        "analysis": analysis,
        "selected_files": selected_files,
        "repository_analysis": repository_analysis,
        "language_statistics": language_statistics,
        "dependencies": dependencies,
        "entry_points": entry_points,
        "directory_tree": directory_tree,
        "manifest_content": manifest_content
    }


if "repository_analysis" in st.session_state:
    st.divider()
    st.header("🤖 AI-Powered Repository Insights")
    st.write(
        "Run the six AI analyses in two separate batches. "
        "Batch 2 becomes available after Batch 1 has completed."
    )

    batch1_col, batch2_col = st.columns(2)

    with batch1_col:
        st.subheader("Batch 1 – Repository Understanding")
        st.caption("Project Summary · Technology Stack · Dependency Analysis")
        run_batch1 = st.button(
            "Generate Batch 1",
            type="primary",
            key="run_gitscope_batch1"
        )

    batch1_keys = [
        "ai_summary",
        "ai_technology_stack",
        "ai_dependency_analysis"
    ]
    batch1_complete = all(key in st.session_state for key in batch1_keys)

    with batch2_col:
        st.subheader("Batch 2 – Technical Intelligence")
        st.caption("Architecture · Code Review · Interview Preparation")
        run_batch2 = st.button(
            "Generate Batch 2",
            type="primary",
            key="run_gitscope_batch2",
            disabled=not batch1_complete
        )

    if not batch1_complete:
        st.info("Complete Batch 1 before generating Batch 2.")
    else:
        st.success("Batch 1 is complete. You can now run Batch 2.")

    # ------------------------------------------
    # BATCH 1: SUMMARY, TECHNOLOGY, DEPENDENCIES
    # ------------------------------------------
    if run_batch1:
        try:
            llm_service = LLMService()
            context = prepare_ai_context()

            if "ai_summary" not in st.session_state:
                with st.spinner("Batch 1: Generating project summary..."):
                    st.session_state["ai_summary"] = llm_service.analyze_summary({
                        "repository_analysis": context["repository_analysis"],
                        "selected_files": context["selected_files"]
                    })
                st.success("Project summary completed.")
            else:
                st.info("Project summary already exists; skipping it.")

            if "ai_technology_stack" not in st.session_state:
                with st.spinner("Batch 1: Analyzing technology stack..."):
                    st.session_state["ai_technology_stack"] = llm_service.analyze_tech_stack({
                        "language_statistics": context["language_statistics"],
                        "dependencies": context["dependencies"],
                        "entry_points": context["entry_points"],
                        "selected_files": context["selected_files"]
                    })
                st.success("Technology stack analysis completed.")
            else:
                st.info("Technology stack analysis already exists; skipping it.")

            if "ai_dependency_analysis" not in st.session_state:
                with st.spinner("Batch 1: Analyzing dependencies..."):
                    st.session_state["ai_dependency_analysis"] = llm_service.analyze_dependencies({
                        "dependencies": context["dependencies"],
                        "manifest_content": context["manifest_content"],
                        "selected_files": ""
                    })
                st.success("Dependency analysis completed.")
            else:
                st.info("Dependency analysis already exists; skipping it.")

            st.success("Batch 1 completed successfully.")
            wait_between_batches()
            st.success("The 65-second pause is complete. Batch 2 is now available.")
            st.rerun()

        except Exception as e:
            st.error(f"Batch 1 failed: {str(e)}")
            st.warning(
                "Any analyses completed before the error have been saved. "
                "Click Generate Batch 1 again to continue; completed analyses "
                "will be skipped."
            )

    # ------------------------------------------
    # BATCH 2: ARCHITECTURE, CODE REVIEW, INTERVIEW
    # ------------------------------------------
    if run_batch2:
        if not all(key in st.session_state for key in batch1_keys):
            st.error("Please complete Batch 1 before running Batch 2.")
        else:
            try:
                llm_service = LLMService()
                context = prepare_ai_context()

                if "ai_architecture" not in st.session_state:
                    with st.spinner("Batch 2: Analyzing project architecture..."):
                        st.session_state["ai_architecture"] = llm_service.analyze_architecture({
                            "directory_tree": context["directory_tree"],
                            "entry_points": context["entry_points"],
                            "repository_analysis": context["repository_analysis"],
                            "selected_files": context["selected_files"]
                        })
                    st.success("Architecture analysis completed.")
                else:
                    st.info("Architecture analysis already exists; skipping it.")

                if "ai_code_review" not in st.session_state:
                    with st.spinner("Batch 2: Reviewing selected source code..."):
                        st.session_state["ai_code_review"] = llm_service.analyze_code_review({
                            "repository_analysis": context["repository_analysis"],
                            "selected_files": context["selected_files"]
                        })
                    st.success("Code review completed.")
                else:
                    st.info("Code review already exists; skipping it.")

                if "ai_interview" not in st.session_state:
                    with st.spinner("Batch 2: Generating interview questions..."):
                        st.session_state["ai_interview"] = llm_service.generate_interview_questions({
                            "project_summary": limit_context(
                                convert_to_prompt_text(st.session_state["ai_summary"]), 150
                            ),
                            "technology_stack": limit_context(
                                convert_to_prompt_text(st.session_state["ai_technology_stack"]), 150
                            ),
                            "architecture_analysis": limit_context(
                                convert_to_prompt_text(st.session_state["ai_architecture"]), 200
                            ),
                            "selected_files": limit_context(context["selected_files"], 100)
                        })
                    st.success("Interview preparation completed.")
                else:
                    st.info("Interview preparation already exists; skipping it.")

                st.success("Batch 2 completed successfully. All six analyses are ready!")

            except Exception as e:
                st.error(f"Batch 2 failed: {str(e)}")
                st.warning(
                    "Any analyses completed before the error have been saved. "
                    "Click Generate Batch 2 again to continue; completed analyses "
                    "will be skipped."
                )


# ==========================================
# DISPLAY AI RESULTS
# ==========================================

result_sections = {
    "ai_summary": ("📋 Project Summary", "Project Summary"),
    "ai_technology_stack": ("💻 Technology Stack", "Technology Stack"),
    "ai_dependency_analysis": ("📦 Dependency Analysis", "Dependency Analysis"),
    "ai_architecture": ("🏗️ Architecture Analysis", "Architecture Analysis"),
    "ai_code_review": ("🔍 Code Review", "Code Review"),
    "ai_interview": ("🎯 Technical Interview Questions", "Interview Preparation")
}

for key, (heading, title) in result_sections.items():

    if key in st.session_state:

        with st.expander(heading, expanded=(key == "ai_summary")):

            result = st.session_state[key]

            if hasattr(result, "model_dump"):
                st.json(result.model_dump())
            else:
                st.write(result)

    else:
        st.info(f"{title} is not available yet. Generate AI insights again.")


def build_pdf_report(report):
    """Create a readable PDF report from the completed AI analysis results."""

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=18 * mm,
        title="GitScope AI Repository Analysis Report",
        author="GitScope AI"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=24,
        textColor=colors.HexColor("#183153"),
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=9,
        textColor=colors.HexColor("#555555"),
        spaceAfter=18
    )

    section_style = ParagraphStyle(
        "ReportSection",
        parent=styles["Heading1"],
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#183153"),
        spaceBefore=12,
        spaceAfter=7,
        keepWithNext=True
    )

    subsection_style = ParagraphStyle(
        "ReportSubsection",
        parent=styles["Heading2"],
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#315477"),
        spaceBefore=7,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        "ReportBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        spaceAfter=5,
        wordWrap="LTR"
    )

    bullet_style = ParagraphStyle(
        "ReportBullet",
        parent=body_style,
        leftIndent=13,
        firstLineIndent=-8,
        bulletIndent=2,
        spaceAfter=3
    )

    story = [
        Paragraph("GitScope AI", title_style),
        Paragraph("Repository Intelligence Analysis Report", subtitle_style),
        Paragraph("Generated AI Insights", section_style)
    ]

    def safe_text(value):
        """Escape report text and replace characters unsupported by built-in PDF fonts."""
        text = str(value)
        text = text.encode("latin-1", errors="replace").decode("latin-1")
        return escape(text).replace("\n", "<br/>")

    def add_value(label, value, depth=0):
        """Recursively add dictionaries, lists and scalar values to the PDF."""
        if isinstance(value, dict):
            if label:
                style = section_style if depth == 0 else subsection_style
                story.append(Paragraph(safe_text(label.replace("_", " ").title()), style))

            for child_label, child_value in value.items():
                add_value(child_label, child_value, depth + 1)

        elif isinstance(value, list):
            if label:
                story.append(
                    Paragraph(safe_text(label.replace("_", " ").title()), subsection_style)
                )

            if not value:
                story.append(Paragraph("None provided.", body_style))
            else:
                for item in value:
                    if isinstance(item, (dict, list)):
                        add_value("", item, depth + 1)
                    else:
                        story.append(
                            Paragraph(
                                safe_text(item),
                                bullet_style,
                                bulletText="•"
                            )
                        )

        else:
            if label:
                display_label = label.replace("_", " ").title()
                text = f"<b>{safe_text(display_label)}:</b> {safe_text(value)}"
            else:
                text = safe_text(value)

            story.append(Paragraph(text, body_style))

    section_titles = {
        "project_summary": "Project Summary",
        "technology_stack": "Technology Stack",
        "dependency_analysis": "Dependency Analysis",
        "architecture_analysis": "Architecture Analysis",
        "code_review": "Code Review",
        "interview_preparation": "Technical Interview Preparation"
    }

    for section_key, section_title in section_titles.items():
        if section_key in report:
            story.append(Paragraph(safe_text(section_title), section_style))
            add_value("", report[section_key], depth=1)
            story.append(Spacer(1, 5))

    def add_page_number(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(18 * mm, 10 * mm, "GitScope AI | Repository Analysis")
        canvas.drawRightString(
            A4[0] - 18 * mm,
            10 * mm,
            f"Page {doc.page}"
        )
        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes


# ==========================================
# DOWNLOAD ANALYSIS REPORT
# ==========================================

required_results = [
    "ai_summary",
    "ai_technology_stack",
    "ai_dependency_analysis",
    "ai_architecture",
    "ai_code_review",
    "ai_interview"
]

if all(key in st.session_state for key in required_results):

    st.divider()

    st.header("📥 Download Analysis Report")

    def result_to_dict(result):
        if hasattr(result, "model_dump"):
            return result.model_dump()
        if isinstance(result, dict):
            return result
        return {"result": str(result)}

    report = {
        "project_summary": result_to_dict(st.session_state["ai_summary"]),
        "technology_stack": result_to_dict(st.session_state["ai_technology_stack"]),
        "dependency_analysis": result_to_dict(st.session_state["ai_dependency_analysis"]),
        "architecture_analysis": result_to_dict(st.session_state["ai_architecture"]),
        "code_review": result_to_dict(st.session_state["ai_code_review"]),
        "interview_preparation": result_to_dict(st.session_state["ai_interview"])
    }

    report_json = json.dumps(
        report,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="📄 Download Complete Analysis (JSON)",
        data=report_json,
        file_name="GitScope_AI_Analysis_Report.json",
        mime="application/json"
    )

    # Generate a PDF version of the same completed report.
    try:
        report_pdf = build_pdf_report(report)

        st.download_button(
            label="📕 Download Complete Analysis (PDF)",
            data=report_pdf,
            file_name="GitScope_AI_Analysis_Report.pdf",
            mime="application/pdf"
        )
    except Exception as pdf_error:
        st.error(f"Could not generate PDF report: {pdf_error}")





st.caption(
    "GitScope AI | Python | LangChain | Groq | Streamlit"
)
