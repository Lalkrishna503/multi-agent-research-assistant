
import streamlit as st
import json

# Import our LangGraph workflow
from workflow.graph import research_graph

# Import document tools
from tools.pdf_guidelines import extract_pdf_guidelines
from tools.docx_exporter import create_word_document
from tools.pdf_exporter import create_pdf_document


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Multi-Agent AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🤖 Research AI")
    st.caption("Multi-Agent Research Assistant")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Home",
            "🔬 New Research",
            "📚 About Project"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.caption("POWERED BY")
    st.write("🧠 Google Gemini")
    st.write("🔗 LangGraph")
    st.write("🌐 Tavily Search")

    st.divider()

    st.caption("Version 1.0")
    st.caption("AI Research Workspace")


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🤖 Multi-Agent AI Research Assistant")

st.write(
    "An intelligent research workspace powered by "
    "five specialized AI agents."
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "🏠 Home":

    st.title("Welcome to Research AI")

    st.write(
        "Your intelligent academic research workspace."
    )

    st.subheader("What can Research AI do?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("AI Agents", "5")

    with col2:
        st.metric("Export Formats", "2")

    with col3:
        st.metric("Research Tools", "3")

    st.divider()

    st.subheader("How it works")

    st.write(
        "Research AI uses five specialized AI agents "
        "to transform a research topic into an academic paper."
    )

    st.markdown(
        """
        1. 🔎 **Research Agent** – Searches for relevant information.
        2. 📊 **Analysis Agent** – Examines research findings.
        3. 🛡️ **Fact-Checking Agent** – Checks claims against evidence.
        4. ✍️ **Writing Agent** – Generates the research paper.
        5. 📋 **Evaluator Agent** – Evaluates the final paper.
        """
    )

    st.info(
        "Select 'New Research' from the sidebar to begin."
    )


# ==========================================
# NEW RESEARCH PAGE
# ==========================================

elif page == "🔬 New Research":

    st.title("🔬 New Research")

    st.write(
        "Enter a topic and customize your academic research paper."
    )

    # ==========================================
    # RESEARCH TOPIC INPUT
    # ==========================================

    topic = st.text_input(
        "Enter your research topic",
        placeholder="Example: Applications of AI in Education"
    )


    # ==========================================
    # RESEARCH PAPER CUSTOMIZATION
    # ==========================================

    st.subheader("📄 Research Paper Settings")

    st.write(
        "Customize the structure and formatting of your research paper."
    )

    col1, col2 = st.columns(2)

    with col1:

        paper_format = st.selectbox(
            "Research Paper Format",
            ["IEEE", "APA", "MLA", "Harvard", "Custom"]
        )

    with col2:

        st.write("**Available Export Formats**")

        st.info(
            "📄 Word Document (.docx)\n\n"
            "📕 PDF Document (.pdf)"
        )


    # ==========================================
    # RESEARCH PAPER SECTIONS
    # ==========================================

    st.write("Choose the sections for your research paper:")

    available_sections = [
        "Abstract",
        "Introduction",
        "Literature Review",
        "Methodology",
        "Results and Discussion",
        "Conclusion",
        "References",
        "Acknowledgement"
    ]

    selected_sections = st.multiselect(
        "Select paper sections",
        available_sections,
        default=[
            "Abstract",
            "Introduction",
            "Literature Review",
            "Methodology",
            "Results and Discussion",
            "Conclusion",
            "References"
        ]
    )


    # ==========================================
    # ADDITIONAL INSTRUCTIONS
    # ==========================================

    custom_instructions = st.text_area(
        "Additional instructions (Optional)",
        placeholder=(
            "Example: Use formal academic language, "
            "include numbered headings, and explain "
            "technical concepts clearly."
        )
    )


    # ==========================================
    # UNIVERSITY GUIDELINES PDF UPLOAD
    # ==========================================

    st.subheader("🎓 University Research Guidelines")

    uploaded_guidelines = st.file_uploader(
        "Upload your university research paper guidelines (PDF)",
        type=["pdf"]
    )

    university_guidelines = ""

    if uploaded_guidelines is not None:

        with st.spinner("Reading university guidelines..."):

            university_guidelines = extract_pdf_guidelines(
                uploaded_guidelines
            )

        if university_guidelines.startswith("Could not read"):

            st.error(university_guidelines)

        elif university_guidelines == "No readable text found in the PDF.":

            st.warning(university_guidelines)

        else:

            st.success(
                "University guidelines extracted successfully!"
            )

            with st.expander("Preview extracted guidelines"):

                st.text(university_guidelines[:3000])


    # ==========================================
    # START RESEARCH
    # ==========================================

    if st.button("Start Research"):

        if topic.strip():

            try:

                # Initialize progress indicators
                progress = st.progress(
                    0,
                    text="Preparing research workflow..."
                )

                status = st.empty()
                agent_progress = st.empty()

                # Agent names
                agent_names = {
                    "research": "Research Agent",
                    "analysis": "Analysis Agent",
                    "fact_check": "Fact-Checking Agent",
                    "writing": "Writing Agent",
                    "evaluation": "Evaluator Agent"
                }

                result = {}

                completed_agents = 0
                completed_agent_names = []

                # Display initial agent status
                agent_progress.markdown(
                    """
                    ⏳ Research Agent — Waiting

                    ⏳ Analysis Agent — Waiting

                    ⏳ Fact-Checking Agent — Waiting

                    ⏳ Writing Agent — Waiting

                    ⏳ Evaluator Agent — Waiting
                    """
                )

                # ==========================================
                # RUN THE FIVE-AGENT WORKFLOW
                # ==========================================

                for event in research_graph.stream(
                    {
                        "topic": topic,
                        "paper_format": paper_format,
                        "selected_sections": selected_sections,
                        "custom_instructions": custom_instructions,
                        "university_guidelines": university_guidelines
                    },
                    stream_mode="updates"
                ):

                    for node_name, output in event.items():

                        agent_name = agent_names.get(
                            node_name,
                            node_name
                        )

                        completed_agents += 1

                        completed_agent_names.append(
                            agent_name
                        )

                        status.info(
                            f"✅ {agent_name} completed!"
                        )

                        # Build agent progress display
                        agent_status = []

                        for name in agent_names.values():

                            if name in completed_agent_names:

                                agent_status.append(
                                    f"✅ {name} — Completed"
                                )

                            else:

                                agent_status.append(
                                    f"⏳ {name} — Waiting"
                                )

                        agent_progress.markdown(
                            "\n\n".join(agent_status)
                        )

                        # Collect workflow results
                        result.update(output)

                        # Update progress bar
                        progress.progress(
                            completed_agents / 5,
                            text=(
                                f"{completed_agents}/5 agents completed"
                            )
                        )

                status.success(
                    "All five agents completed successfully!"
                )

                st.success(
                    "Research completed successfully!"
                )


                # ==========================================
                # RESEARCH RESULTS TABS
                # ==========================================

                st.divider()

                st.header("📊 Research Results")

                tab1, tab2, tab3, tab4 = st.tabs([
                    "📄 Final Report",
                    "📊 Analysis",
                    "🛡️ Fact Checking",
                    "⭐ Evaluation"
                ])


                # ==========================================
                # TAB 1: FINAL RESEARCH REPORT
                # ==========================================

                with tab1:

                    st.subheader("Final Research Report")

                    st.markdown(result["final_report"])

                    st.divider()

                    st.subheader("Download Your Research Paper")

                    download_col1, download_col2 = st.columns(2)

                    with download_col1:

                        word_file = create_word_document(
                            result["final_report"]
                        )

                        st.download_button(
                            label="📄 Download Word Document",
                            data=word_file,
                            file_name="Research_Paper.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                        )

                    with download_col2:

                        pdf_file = create_pdf_document(
                            result["final_report"]
                        )

                        st.download_button(
                            label="📕 Download PDF Document",
                            data=pdf_file,
                            file_name="Research_Paper.pdf",
                            mime="application/pdf"
                        )


                # ==========================================
                # TAB 2: RESEARCH ANALYSIS
                # ==========================================

                with tab2:

                    st.subheader("Research Analysis")

                    st.markdown(result["analysis_data"])


                # ==========================================
                # TAB 3: FACT CHECKING
                # ==========================================

                with tab3:

                    st.subheader("Fact-Checking Results")

                    st.markdown(result["fact_check_data"])


                # ==========================================
                # TAB 4: QUALITY EVALUATION
                # ==========================================

                with tab4:

                    st.subheader("⭐ Quality Evaluation")

                    try:

                        # Convert JSON response into Python data
                        evaluation_data = json.loads(
                            result["evaluation"].strip()
                        )

                        # Overall score
                        overall_score = evaluation_data["overall_score"]

                        st.subheader("Overall Research Quality")

                        score_col1, score_col2 = st.columns(2)

                        with score_col1:

                            st.metric(
                                "Overall Score",
                                f"{overall_score}/100"
                            )

                        with score_col2:

                            decision = evaluation_data["final_decision"]

                            if decision == "Approved":

                                st.success(
                                    f"Final Decision: {decision}"
                                )

                            else:

                                st.warning(
                                    f"Final Decision: {decision}"
                                )

                        st.divider()

                        # Individual evaluation scores
                        st.subheader("Evaluation Criteria")

                        criteria = evaluation_data["criteria"]

                        criteria_names = list(criteria.keys())

                        for index in range(0, len(criteria_names), 2):

                            col1, col2 = st.columns(2)

                            with col1:

                                name = criteria_names[index]
                                details = criteria[name]

                                score = max(
                                    0,
                                    min(100, int(details["score"]))
                                )

                                st.metric(
                                    name,
                                    f"{score}/100"
                                )

                                st.progress(score / 100)

                                st.caption(details["feedback"])

                            if index + 1 < len(criteria_names):

                                with col2:

                                    name = criteria_names[index + 1]
                                    details = criteria[name]

                                    score = max(
                                        0,
                                        min(100, int(details["score"]))
                                    )

                                    st.metric(
                                        name,
                                        f"{score}/100"
                                    )

                                    st.progress(score / 100)

                                    st.caption(details["feedback"])

                        st.divider()

                        # Strengths
                        st.subheader("✅ Strengths")

                        for item in evaluation_data["strengths"]:

                            st.write(f"• {item}")

                        # Weaknesses
                        st.subheader("⚠️ Weaknesses")

                        for item in evaluation_data["weaknesses"]:

                            st.write(f"• {item}")

                        # Missing information
                        st.subheader("📌 Missing Information")

                        for item in evaluation_data["missing_information"]:

                            st.write(f"• {item}")

                        # Improvement suggestions
                        st.subheader("💡 Improvement Suggestions")

                        for item in evaluation_data["improvement_suggestions"]:

                            st.write(f"• {item}")

                    except (
                        json.JSONDecodeError,
                        KeyError,
                        TypeError,
                        ValueError
                    ):

                        st.warning(
                            "The evaluation response could not be "
                            "displayed in the structured format."
                        )

                        st.markdown(result["evaluation"])


            except Exception as error:

                st.error(
                    f"An error occurred: {error}"
                )

        else:

            st.warning(
                "Please enter a research topic."
            )


# ==========================================
# ABOUT PROJECT PAGE
# ==========================================

elif page == "📚 About Project":

    st.title("📚 About Research AI")

    st.write(
        "Multi-Agent AI Research Assistant is an AI-powered "
        "application designed to simplify academic research."
    )

    st.divider()

    st.subheader("Project Technologies")

    st.markdown(
        """
        - **Python** – Main programming language
        - **Google Gemini** – AI language model
        - **LangGraph** – Multi-agent workflow orchestration
        - **Tavily** – Web search
        - **Streamlit** – User interface
        - **ReportLab** – PDF generation
        - **Python-docx** – Word document generation
        """
    )

    st.divider()

    st.subheader("Five Specialized Agents")

    st.markdown(
        """
        1. 🔎 Research Agent
        2. 📊 Analysis Agent
        3. 🛡️ Fact-Checking Agent
        4. ✍️ Writing Agent
        5. 📋 Evaluator Agent
        """
    )

    st.divider()

    st.subheader("Project Workflow")

    st.code(
        "Research → Analysis → Fact-Checking → Writing → Evaluation",
        language="text"
    )

    st.caption(
        "Multi-Agent AI Research Assistant | Version 1.0"
    )
