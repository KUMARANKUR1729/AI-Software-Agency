import os
import subprocess
import sys

# 1. Helper to save code to a file
def save_code_to_file(code, filename):
    """
    Saves the generated code string to the workspace folder.
    """
    # Ensure workspace directory exists
    workspace_dir = "workspace"
    if not os.path.exists(workspace_dir):
        os.makedirs(workspace_dir)
    
    # Full path to the file
    file_path = os.path.join(workspace_dir, filename)
    
    # Write the code
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code)
    
    return file_path

# 2. Helper to run the code
def run_code(file_path, language):
    """
    Runs the code and returns the output (pass/fail).
    """
    try:
        # A. Setup the command based on language
        if language.lower() == "python":
            # Use the current python executable to run the script
            cmd = [sys.executable, file_path]
        
        elif language.lower() == "java":
            # For Java 11+, we can run single-file source code directly
            # Note: User must have java installed and in PATH
            cmd = ["java", file_path]
            
        else:
            return "Error", f"Unsupported language: {language}"

        # B. Execute the command
        # timeout=10 seconds prevents infinite loops crashing your PC
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            timeout=10
        )
        
        # C. Check results
        if result.returncode == 0:
            # Success! Return the standard output
            return "Success", result.stdout
        else:
            # Failure! Return the error message
            return "Error", result.stderr

    except subprocess.TimeoutExpired:
        return "Error", "Execution timed out (took longer than 10 seconds)."
    except Exception as e:
        return "Error", str(e)# 3. Helper to clean the raw LLM output
def clean_code_output(code_text):
    """
    Removes markdown backticks and language identifiers 
    (e.g., ```python ... ```) from the LLM response.
    """
    clean_text = code_text.strip()
    
    # Remove starting ```python or ```java or ```
    if clean_text.startswith("```"):
        # Find the first newline to skip the language name
        first_newline = clean_text.find("\n")
        if first_newline != -1:
            clean_text = clean_text[first_newline+1:]
            
    # Remove ending ```
    if clean_text.endswith("```"):
        clean_text = clean_text[:-3]
        
    return clean_text.strip()