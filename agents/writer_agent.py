
from gemini_client import generate_response


def writer_agent(
    research_data,
    analysis_data,
    fact_check_data,
    paper_format,
    selected_sections,
    custom_instructions,
    university_guidelines,
    sources
):
    """
    Writing Agent:
    Creates a customized research paper using
    supplied research evidence and source information.
    """

    # Convert selected sections into an ordered list
    section_list = "\n".join(
        f"## {index}. {section}"
        for index, section in enumerate(selected_sections, start=1)
    )

    # Prepare source information with titles, URLs, and content
    source_list = "\n\n".join(
        f"""
        SOURCE [{index}]
        Title: {source.get('title', 'Unknown title')}
        URL: {source.get('url', 'URL unavailable')}
        Available Information:
        {source.get('content', 'No search-result content available')}
        """
        for index, source in enumerate(sources, start=1)
    )

    prompt = f"""
    You are a professional academic research paper writer.

    RESEARCH INFORMATION:
    {research_data}

    ANALYSIS:
    {analysis_data}

    FACT-CHECKING RESULTS:
    {fact_check_data}

    AVAILABLE SOURCE INFORMATION:
    {source_list}

    STUDENT'S SELECTED PAPER FORMAT:
    {paper_format}

    STUDENT'S SELECTED SECTIONS:
    {section_list}

    ADDITIONAL STUDENT INSTRUCTIONS:
    {custom_instructions}

    UNIVERSITY RESEARCH GUIDELINES:
    {university_guidelines}

    YOUR TASK:

    Create a complete academic research paper using
    the supplied research information and available sources.

    IMPORTANT TITLE REQUIREMENTS:
    - Start with a meaningful research paper title.
    - Display the title as a Markdown heading using #.
    - Never skip the title.

    SECTION REQUIREMENTS:
    - Include only the sections selected by the student.
    - Follow the exact section order provided.
    - Use clear headings for every section.
    - Include a References section if selected.

    CITATION REQUIREMENTS:
    - Use the supplied source information as evidence.
    - Use numbered citations such as [1], [2], and [3].
    - Every citation number must match its source number.
    - Place citations immediately after the claims they support.
    - Use multiple relevant sources when they provide
      useful evidence for different claims.
    - Do not force irrelevant sources into the paper.
    - Never invent citation numbers.
    - Never invent authors, publication dates, titles, or URLs.
    - Do not cite a source unless its available information
      is relevant to the claim.
    - If the available evidence does not support a claim,
      clearly identify the uncertainty.

    REFERENCES REQUIREMENTS:
    - Include the actual titles and URLs from the supplied sources.
    - Preserve the original source numbering.
    - Do not add sources that were not supplied.
    - Do not invent missing bibliographic information.

    FORMAT REQUIREMENTS:
    - Follow the general academic conventions of
      the selected format: {paper_format}.
    - For Custom format, follow the student's instructions.
    - Keep formatting consistent.
    - Use numbered source markers [1], [2], etc.,
  consistently throughout the paper and References section.
    - Follow university guidelines where available.

    WRITING INSTRUCTIONS:
    - Use formal academic language.
    - Organize information logically.
    - Avoid unnecessary repetition.
    - Do not invent facts or statistics.
    - Use the supplied fact-checking results.
    - Clearly identify claims that need verification.
    - Base conclusions on the available evidence.
    """

    return generate_response(prompt)
