# Project setup (Windows PowerShell)

This project uses a Python virtual environment.

Steps to create and use the venv (PowerShell):

1. Create the virtual environment in the project root:

   python -m venv .venv

2. Upgrade pip (optional but recommended):

   .\.venv\Scripts\python -m pip install --upgrade pip

3. Install dependencies:

   .\.venv\Scripts\python -m pip install -r requirements.txt

4. Activate the venv for your PowerShell session:

   # Interactive activation (recommended)
   .\.venv\Scripts\Activate.ps1

   # If Activate.ps1 is blocked by execution policy, you can run (one-time) from an elevated prompt:
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser; .\.venv\Scripts\Activate.ps1

5. Run the project with the venv Python:

   .\.venv\Scripts\python main.py

Notes:
- The requirements list currently contains `google-generative-ai` which provides `google.generativeai` used in `client.py`.
- If you prefer, replace `.venv` with another name, but adjust the commands accordingly.
