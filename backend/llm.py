import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    print("WARNING: GOOGLE_API_KEY not found in environment. LLM calls will fail.")

def call_llm(system_prompt: str, user_text: str) -> list:
    """
    Calls the Gemini LLM with a system prompt and document text.
    Returns a list of structured test cases.
    """
    if not api_key:
        return [{"id": "ERR-001", "requirement": "API Key Missing", "test_case": "Please configure GOOGLE_API_KEY", "status": "Error"}]

    try:
        #model = genai.GenerativeModel('gemini-1.5-flash')
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Construct the final prompt
        full_prompt = f"{system_prompt}\n\nDocument Content:\n{user_text}\n\nReturn the result ONLY as a JSON array of objects with keys: id, requirement, test_case, status."
        
        response = model.generate_content(full_prompt)
        
        # Attempt to parse the response as JSON
        # Gemini sometimes wraps JSON in markdown code blocks
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:-3].strip()
        elif response_text.startswith("```"):
            response_text = response_text[3:-3].strip()
            
        test_cases = json.loads(response_text)
        return test_cases
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return [{"id": "ERR-002", "requirement": "LLM Error", "test_case": str(e), "status": "Error"}]
