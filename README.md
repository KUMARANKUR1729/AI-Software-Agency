# 🤖 Autonomous AI Software Agency
*Built with Python, Streamlit, and Google Gemini*

## Project Overview
This is an Agentic AI application that functions as a mini-software development company. It consists of 4 autonomous agents working in a loop:

* **Agent 1 (Coder):** Writes Python/Java code based on user requirements.
* **Agent 2 (Builder):** Saves and executes the code in a secure environment.
* **Agent 3 (Tester):** Analyzes the output and verifies if it matches the requirements.
* **Agent 4 (Orchestrator):** Manages the loop, handling errors and retries automatically.

## 🚀 How to Run
1.  **Clone/Download** this repository.
2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Setup API Key:**
    * Create a file named `.env`
    * Add your key: `GOOGLE_API_KEY=your_key_here`
4.  **Run the App:**
    ```bash
    streamlit run app.py
    ```

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **AI Brain:** Google Gemini 1.5 Flash
* **Backend:** Python Subprocess for code execution