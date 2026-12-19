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

The application follows this workflow:

Research Agent → Analysis Agent → Fact-Checking Agent → Writing Agent → Evaluator Agent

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