import streamlit as st
import time
from agents import agent_coder, agent_tester
from tools import save_code_to_file, run_code, clean_code_output

st.set_page_config(page_title="AI Code Factory", layout="wide")
st.title("🤖 Autonomous AI Software Agency")
st.subheader("Orchestrator Agent: Managing the Loop")

# Sidebar for settings
with st.sidebar:
    st.header("Project Settings")
    language = st.selectbox("Programming Language", ["python", "java"])
    max_retries = st.slider("Max Retries (Self-Healing)", 1, 5, 3)

# Main Input
user_req = st.text_area("Describe the software you want to build:", height=100, 
                        value="Write a python script that creates a list of 5 cities, sorts them alphabetically, and prints them.")

if st.button("🚀 Start Project"):
    
    if not user_req:
        st.warning("Please describe a task first.")
        st.stop()

    # --- THE ORCHESTRATOR LOOP ---
    
    # Variables to track the loop
    attempts = 0
    success = False
    error_history = None # Keeps track of what went wrong in previous turns
    
    # We use a status container to show the "Thinking" process cleanly
    with st.status("🤖 Agents are working...", expanded=True) as status:
        
        while attempts < max_retries:
            attempts += 1
            st.write(f"--- **Attempt {attempts}/{max_retries}** ---")
            
            # ---------------------------------------------------------
            # 1. AGENT 1: The Coder (Writes or Fixes Code)
            # ---------------------------------------------------------
            if error_history:
                st.write(f"❌ **Agent 1 (Coder):** Fixing previous error...")
            else:
                st.write(f"📝 **Agent 1 (Coder):** Writing fresh code...")
                
            raw_code = agent_coder(user_req, language, error_history)
            cleaned_code = clean_code_output(raw_code)
            
            # Show the code being tried
            with st.expander(f"View Code (Attempt {attempts})"):
                st.code(cleaned_code, language=language.lower())
            
            # ---------------------------------------------------------
            # 2. AGENT 2: The Builder (Saves and Runs)
            # ---------------------------------------------------------
            file_name = "generated_task.py" if language.lower() == "python" else "Main.java"
            file_path = save_code_to_file(cleaned_code, file_name)
            
            st.write(f"⚙️ **Agent 2 (Builder):** Running {file_name}...")
            exec_status, exec_output = run_code(file_path, language)
            
            if exec_status == "Error":
                # FAILED TO RUN -> LOOP BACK
                st.error(f"💥 Run Failed: {exec_output}")
                error_history = exec_output # Pass error to Agent 1 in next loop
                continue # Jump to next iteration of while loop
            
            # If we get here, the code ran successfully!
            st.write(f"✅ Code ran successfully. Output: \n`{exec_output.strip()}`")
            
            # ---------------------------------------------------------
            # 3. AGENT 3: The Tester (QA Check)
            # ---------------------------------------------------------
            st.write(f"🕵️ **Agent 3 (Tester):** Verifying output...")
            test_result = agent_tester(user_req, exec_output)
            
            if "PASS" in test_result:
                st.success("🎉 QA Test Passed!")
                success = True
                status.update(label="Project Completed Successfully!", state="complete")
                break # EXIT THE LOOP
            else:
                # CODE RAN BUT WRONG ANSWER -> LOOP BACK
                st.warning(f"QA Failed: {test_result}")
                error_history = f"The code ran, but the output was wrong. QA Feedback: {test_result}"
        
        # --- END OF LOOP ---
        
        if not success:
            status.update(label="Project Failed after Max Retries", state="error")
            st.error("The agents could not complete the task within the limit.")