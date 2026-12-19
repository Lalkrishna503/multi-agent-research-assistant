
import time

from google import genai
from config import GEMINI_API_KEY
from google.genai.errors import APIError


# Create one shared Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(prompt, max_retries=3):
    """
    Generates Gemini responses with automatic retry handling.

    If Gemini is temporarily unavailable,
    the function waits and tries again.
    """

    for attempt in range(max_retries):

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text or ""

        except APIError as error:

            # Retry temporary server errors
            if error.code in [429, 500, 502, 503, 504]:

                if attempt < max_retries - 1:

                    wait_time = 5 * (attempt + 1)

                    print(
                        f"Gemini temporarily unavailable. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise error

            else:
                raise error

    return ""
