import google.generativeai as genai
import json
import os
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

def get_match_results(resume_text, job_desc):
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Analyze the following Resume against the Job Description.
    Return ONLY a JSON object with these keys:
    - score: (int 0-100)
    - matched_skills: (list)
    - missing_skills: (list)
    - summary: (2-sentence analysis)
    
    Resume: {resume_text}
    JD: {job_desc}
    """
    
    response = model.generate_content(prompt)
    content = response.text.replace('```json', '').replace('```', '').strip()
    return json.loads(content)