
from gemini_client import generate_response


def evaluator_agent(
    report,
    research_data,
    fact_check_data,
    paper_format,
    selected_sections
):
    """
    Quality Evaluation Agent:
    Evaluates the final research paper and returns
    structured evaluation results.
    """

    selected_section_list = "\n".join(
        f"- {section}" for section in selected_sections
    )

    prompt = f"""
    You are a professional academic research paper evaluator.

    STUDENT'S SELECTED PAPER FORMAT:
    {paper_format}

    STUDENT'S SELECTED SECTIONS:
    {selected_section_list}

    FINAL RESEARCH REPORT:
    {report}

    ORIGINAL RESEARCH:
    {research_data}

    FACT-CHECKING RESULTS:
    {fact_check_data}

    EVALUATION CRITERIA:

    1. Completeness
    2. Clarity and Readability
    3. Academic Structure
    4. Evidence and Accuracy
    5. Writing Quality
    6. References and Citations

    SCORING SYSTEM:

    Give each criterion a score between 0 and 100.

    Calculate the overall score as the average
    of the six criterion scores.

    IMPORTANT RULES:

    - Base evaluation only on supplied information.
    - Do not invent facts or evidence.
    - Pay special attention to unsupported claims.
    - Do not approve unsupported claims as verified.
    - Evaluate only the selected sections.
    - Do not penalize intentionally excluded sections.
    - Consider the selected paper format.
    - Do not claim citations or URLs were independently verified.
    - Explain weaknesses and provide practical suggestions.

    FINAL DECISION:

    Approved:
    The report is sufficiently complete, well structured,
    and has no major unresolved evidence problems.

    Needs Improvement:
    The report contains important unsupported claims,
    missing selected sections, or significant writing issues.

    OUTPUT FORMAT:

    Return ONLY valid JSON.

    Use exactly this structure:

    {{
        "overall_score": 80,
        "criteria": {{
            "Completeness": {{
                "score": 80,
                "feedback": "Explanation"
            }},
            "Clarity and Readability": {{
                "score": 80,
                "feedback": "Explanation"
            }},
            "Academic Structure": {{
                "score": 80,
                "feedback": "Explanation"
            }},
            "Evidence and Accuracy": {{
                "score": 80,
                "feedback": "Explanation"
            }},
            "Writing Quality": {{
                "score": 80,
                "feedback": "Explanation"
            }},
            "References and Citations": {{
                "score": 80,
                "feedback": "Explanation"
            }}
        }},
        "strengths": [
            "Strength 1",
            "Strength 2"
        ],
        "weaknesses": [
            "Weakness 1",
            "Weakness 2"
        ],
        "missing_information": [
            "Missing information 1"
        ],
        "improvement_suggestions": [
            "Suggestion 1",
            "Suggestion 2"
        ],
        "final_decision": "Approved"
    }}

    ADDITIONAL RULES:

    - Replace example scores and feedback with actual evaluation.
    - Ensure overall_score is the average of all six scores.
    - Use only "Approved" or "Needs Improvement" as final_decision.
    - Return valid JSON without Markdown code fences.
    """

    return generate_response(prompt)
