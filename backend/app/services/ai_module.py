import os
import json
import google.genai as genai
from dotenv import load_dotenv

# --- Environment Variable Loading (Unchanged) ---
load_dotenv()
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

# --- AI Configuration (Updated for new google.genai package) ---
client = None
if GOOGLE_API_KEY:
    client = genai.Client(api_key=GOOGLE_API_KEY)
else:
    print("CRITICAL WARNING: GOOGLE_API_KEY not found in environment variables. AI features will not work.")


# --- REFACTOR: The model finding logic is updated to use the latest correct model name. ---
def find_available_model():
    """Finds the best available Gemini model, using the stable '1.5 flash' version."""
    # Using the latest model name as of 2024.
    model_name = 'gemini-2.5-flash'
    print(f"✅ Using stable model: {model_name}")
    return model_name


def generate_deep_dive_insights(projects: list, leads: list, employees: list) -> dict:
    """
    Analyzes business data using the Google Gemini Pro model.
    This function will always attempt a live API call.
    """
    if not client:
        return {"error": "The Google AI API key is not configured on the server. Please check the .env file."}

    model_name = find_available_model()

    # The prompt remains unchanged.
    prompt = f"""
    You are a world-class business analyst for a tech consultancy named "Thingslista Automation LLP".
    Your task is to provide a "Deep Dive" analysis based on raw data samples.
    Analyze the following data sets and provide your analysis as a single JSON object.

    DATA:
    - Sample of At-Risk or Delayed Projects: {json.dumps(projects[:5], default=str)}
    - Sample of Recent High-Value Leads: {json.dumps(leads[:5], default=str)}
    - Sample of Employee Performance: {json.dumps(employees[:5], default=str)}

    REQUIRED JSON OUTPUT FORMAT:
    {{
      "executive_summary": "A concise, 1-2 sentence high-level overview of the entire business.",
      "project_analysis": {{ "title": "Project Health Analysis", "observation": "...", "recommendation": "..." }},
      "sales_analysis": {{ "title": "Sales & Lead Funnel Analysis", "observation": "...", "recommendation": "..." }},
      "workforce_analysis": {{ "title": "Workforce & Productivity Analysis", "observation": "...", "recommendation": "..." }}
    }}
    """
    try:
        print(f"🚀 Calling Google AI API ({model_name}) for fresh insights...")
        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )
        
        # Extract text from the response
        if response.candidates and response.candidates[0].content.parts:
            cleaned_response = response.candidates[0].content.parts[0].text.strip().replace("```json", "").replace("```", "")
        else:
            raise ValueError("No content in response")
        
        insights = json.loads(cleaned_response)
        
        print("✅ Successfully received insights from Google AI.")
        return insights

    except Exception as e:
        print(f"🔥 Error calling Google AI API: {e}")
        return {"error": f"Failed to get insights from Google AI. Reason: {str(e)}"}

