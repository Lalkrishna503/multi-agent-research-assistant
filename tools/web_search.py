
import os
from dotenv import load_dotenv
from tavily import TavilyClient


# Load API keys from the .env file
load_dotenv()


# Create Tavily client
tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def web_search(topic):
    """
    Web Search Tool:
    Searches the internet using Tavily
    and returns relevant search results.
    """

    # Search the internet
    response = tavily_client.search(
        query=topic,
        search_depth="advanced",
        max_results=5,
        include_answer=False
    )

    # Store valid search results
    results = []

    for item in response.get("results", []):

        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        content = (item.get("content") or "").strip()

        # Skip results without a title or URL
        if not title or not url:
            continue

        results.append({
            "title": title,
            "url": url,
            "content": content
        })

    return results
