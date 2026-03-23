from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def get_company_background(company_name: str) -> str:
    prompt = f"Give a 3-sentence background on '{company_name}': industry, size, and what they're known for technically."
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text
