
import requests
from bs4 import BeautifulSoup


def extract_webpage_content(url):
    """
    Downloads a webpage and extracts its readable text.

    Returns an empty string if extraction fails.
    """

    try:
        # Send a request to the webpage
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        # Check whether the request was successful
        response.raise_for_status()

        # Parse the webpage HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary webpage elements
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        # Extract readable text
        page_text = soup.get_text(separator=" ", strip=True)

        # Limit the extracted content
        return page_text[:2500]

    except requests.RequestException as error:
        print(f"Webpage extraction failed: {error}")
        return ""
