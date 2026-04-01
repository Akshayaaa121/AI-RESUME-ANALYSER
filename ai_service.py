import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_resume(resume_text, mode):
    # This automatically finds the best available 'flash' model to avoid 404s
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    model_name = 'models/gemini-1.5-flash' if 'models/gemini-1.5-flash' in available_models else available_models[0]
    
    model = genai.GenerativeModel(model_name)

    # Prompt Engineering: Customizing the 'Persona'
    prompts = {
        "ATS Optimization": f"Act as an ATS scanner. Identify missing keywords and formatting issues in this resume: {resume_text}",
        "Professional Summary": f"Write a compelling 3-line professional summary for this person: {resume_text}",
        "Interview Prep": f"Based on this resume, generate 5 tough interview questions: {resume_text}"
    }

    response = model.generate_content(prompts[mode])
    return response.text