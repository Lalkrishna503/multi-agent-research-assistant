
from gemini_client import generate_response
from tools.web_search import web_search
from tools.webpage_extractor import extract_webpage_content


def research_agent(topic):
    """
    Research Agent:
    Searches the web, extracts webpage content,
    and generates a research report.
    """

    # Step 1: Search the internet
    search_results = web_search(topic)

    # Handle empty search results
    if not search_results:
        return {
            "report": (
                f"# Research Report: {topic}\n\n"
                "No search results were found for this topic. "
                "Please try a different or more specific research topic."
            ),
            "source_information": "",
            "sources": []
        }

    # Step 2: Extract content from webpages
    source_information = ""

    for index, result in enumerate(search_results, start=1):

        url = result["url"]

        print(f"Extracting source {index}: {result['title']}")

        webpage_content = extract_webpage_content(url)

        # Include only successfully extracted content
        if webpage_content and webpage_content.strip():

            source_information += f"""
            Source {index}
            Title: {result['title']}
            URL: {url}

            Extracted Content:
            {webpage_content}
            """

            print(f"Source {index} extracted successfully.")

        else:
            print(f"Source {index} skipped because extraction failed.")

    # Step 3: Prepare Gemini prompt
    if source_information.strip():

        research_information = source_information

    else:

        research_information = (
            "No webpage content could be extracted successfully. "
            "Do not invent research findings. Clearly explain "
            "that sufficient research evidence is unavailable."
        )

    prompt = f"""
    You are a professional research assistant.

    Research Topic:
    {topic}

    Research Information:
    {research_information}

    Prepare a professional research report using these headings:

    1. Introduction
    2. Important Facts
    3. Key Findings
    4. Detailed Analysis
    5. Conclusion

    Instructions:
    - Use only the successfully extracted webpage information.
    - Do not invent facts or statistics.
    - Clearly identify uncertain information.
    - Do not treat failed webpage extractions as evidence.
    - If evidence is insufficient, clearly mention this limitation.
    - Use clear and professional language.
    """

    # Step 4: Generate research report
    report = generate_response(prompt)

    # Step 5: Attach all original source URLs
    sources_text = "\n\n## Sources\n\n"

    for index, result in enumerate(search_results, start=1):

        sources_text += (
            f"{index}. **{result['title']}**\n"
            f"   URL: {result['url']}\n\n"
        )

    # Step 6: Return research report and source information
    return {
        "report": report.rstrip() + sources_text,
        "source_information": source_information,
        "sources": search_results
    }
