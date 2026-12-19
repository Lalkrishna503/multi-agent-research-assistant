
from gemini_client import generate_response


def analysis_agent(research_data):
    """
    Analysis Agent:
    Examines research information and identifies important findings.
    """

    prompt = f"""
    You are a professional research analyst.

    Analyze the following research information:

    {research_data}

    Provide your analysis under these headings:

    1. Main Ideas
    2. Important Findings
    3. Benefits
    4. Limitations
    5. Patterns and Relationships
    6. Missing Information

    Use clear and simple language.
    Base your analysis on the supplied information.
    Do not invent facts.
    """
    
    return generate_response(prompt)
