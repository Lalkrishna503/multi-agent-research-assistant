# Multi-Agent AI Research Assistant

An AI-powered academic research assistant built using Python, Google Gemini, and LangGraph. The system uses five specialized AI agents to research, analyze, fact-check, write, and evaluate academic research papers.

## Features

- **Automated Web Research:** Searches the web for relevant research information using Tavily.
- **Content Extraction:** Extracts readable information from webpages.
- **AI Analysis:** Identifies important findings, benefits, limitations, and patterns.
- **Evidence-Based Fact Checking:** Compares research claims against extracted webpage evidence.
- **Academic Paper Generation:** Generates customized research papers using different academic formats.
- **Quality Evaluation:** Evaluates the generated paper using six quality criteria.
- **Document Export:** Downloads research papers in Word and PDF formats.
- **Custom Guidelines:** Supports student instructions and uploaded university guidelines in PDF format.

## AI Agents

| Agent | Responsibility |
|---|---|
| Research Agent | Searches and collects research information |
| Analysis Agent | Analyzes research findings |
| Fact-Checking Agent | Checks claims against extracted evidence |
| Writing Agent | Generates the academic research paper |
| Evaluator Agent | Evaluates the final paper |

## Technology Stack

- Python
- Google Gemini API
- LangGraph
- Streamlit
- Tavily Search API
- BeautifulSoup
- Requests
- PyPDF
- python-docx
- ReportLab

## Project Architecture

The application uses a sequential multi-agent workflow orchestrated by LangGraph.

```mermaid
flowchart TD
    A([User Input: Research Topic]) --> B[Research Agent]
    B --> C[Analysis Agent]
    C --> D[Fact-Checking Agent]
    D --> E[Writing Agent]
    E --> F[Evaluator Agent]
    F --> G([Final Research Paper])

    H[(Tavily Web Search)] --> B
    B --> I[Webpage Content Extraction]
    I --> B

    J[Google Gemini API] -.-> B
    J -.-> C
    J -.-> D
    J -.-> E
    J -.-> F

    G --> K[Streamlit Interface]
    K --> L[Word Export]
    K --> M[PDF Export]
```

### Agent Responsibilities

1. **Research Agent:** Searches the web and extracts relevant information.
2. **Analysis Agent:** Identifies findings, benefits, limitations, and patterns.
3. **Fact-Checking Agent:** Compares research claims against extracted evidence.
4. **Writing Agent:** Generates the customized academic research paper.
5. **Evaluator Agent:** Scores the final paper and provides improvement suggestions.

### Workflow Orchestration

LangGraph manages the execution and communication between the five specialized agents. Google Gemini powers their AI tasks, while Streamlit provides the interactive user interface.

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd multi-agent-research-assistant
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment on Windows:

   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file in the project root and add your API keys:

   ```env
   GEMINI_API_KEY=your_gemini_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

   Keep your API keys private. Never upload your `.env` file to GitHub.

## Run the Application

```bash
streamlit run app.py
```

## Evaluation Criteria

The Evaluator Agent assesses the research paper using:

1. Completeness
2. Clarity and Readability
3. Academic Structure
4. Evidence and Accuracy
5. Writing Quality
6. References and Citations

It provides an overall score, feedback, strengths, weaknesses, missing information, and improvement suggestions.

## Important Note

Fact-checking compares generated research claims with the webpage evidence successfully extracted by the application. It does not independently verify the truth of the original sources.

## Project Purpose

This project demonstrates practical implementation of multi-agent AI workflows, LLM integration, web research, document processing, and AI-powered evaluation using Python.