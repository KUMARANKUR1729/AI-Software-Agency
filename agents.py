import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API Key once here
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-pro-latest')

# --- AGENT 1: THE CODER ---
def agent_coder(user_request, language="python", error_history=None):
    """
    Generates code based on user request. 
    If error_history is provided, it attempts to fix the code.
    """
    
    # Base System Instruction
    system_prompt = f"""
    You are an expert {language} programmer.
    Your task is to write a COMPLETE, RUNNABLE script.
    
    RULES:
    1. Output ONLY the code. Do not output explanations or markdown headers.
    2. If using Python, use standard libraries where possible.
    3. If using Java, ensure the class is named 'Main' so it runs easily.
    4. Do not ask for user input (input()) because this runs in an automated environment. Hardcode test values if needed.
    """

    # If there is a previous error, we add it to the prompt (Self-Correction)
    if error_history:
        prompt = f"""
        {system_prompt}
        
        PREVIOUS CODE FAILED WITH ERROR:
        {error_history}
        
        Please rewrite the code to fix this error.
        """
    else:
        prompt = f"""
        {system_prompt}
        
        USER REQUEST:
        {user_request}
        """

    response = model.generate_content(prompt)
    return response.text

# --- AGENT 3: THE TESTER ---
def agent_tester(original_request, actual_output):
    """
    Analyzes the output to see if it satisfies the user's request.
    Returns: "PASS" or "FAIL: reason"
    """
    prompt = f"""
    You are a QA Testing Agent.
    
    User Wanted: "{original_request}"
    
    Actual Output from Code:
    "{actual_output}"
    
    Task:
    Does the Actual Output match what the user wanted?
    - If YES, output exactly: "PASS"
    - If NO, output: "FAIL: [Reason why]"
    
    Be lenient with formatting, but strict with facts/numbers.
    """
    
    response = model.generate_content(prompt)
    return response.text.strip()