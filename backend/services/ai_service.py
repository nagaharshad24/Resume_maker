import google.generativeai as genai
import os

# Configure API key
genai.configure(api_key=os.environ.get('GOOGLE_API_KEY'))

def generate_resume_content(job_title, current_content):
    """
    Generates resume content based on job title and existing content.
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""
    You are a professional resume writer. Generate a professional summary and a list of 5 key skills for a {job_title}.
    
    Return the response in JSON format with the following structure:
    {{
        "summary": "Professional summary text...",
        "skills": ["Skill 1", "Skill 2", "Skill 3", "Skill 4", "Skill 5"]
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error generating content: {e}")
        return None

def generate_interview_questions(job_role):
    """
    Generates interview questions for a specific role.
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""
    Generate 5 technical interview questions for a {job_role} position.
    Return the response as a JSON array of strings.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error generating questions: {e}")
        return None
