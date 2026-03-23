from google import genai
from config import GEMINI_API_KEY, YOUR_PROFILE

client = genai.Client(api_key=GEMINI_API_KEY)

def score_job(job_title: str, description: str) -> float:
    prompt = f"""
    My profile: Skills={YOUR_PROFILE['skills']}, Preferred roles={YOUR_PROFILE['preferred_roles']},
    Experience={YOUR_PROFILE['experience_level']}, Avoid={YOUR_PROFILE['avoid']}.

    Job: Title="{job_title}", Description="{description[:500]}"

    Return ONLY a decimal alignment score between 0.0 and 1.0. No explanation.
    """
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    try:
        return float(response.text.strip())
    except:
        return 0.5

