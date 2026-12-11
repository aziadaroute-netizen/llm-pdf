# llm-pdf
chat with your pdf


# Modules 
- LLM-Module

Python 3.10–3.12 recommended. From the extracted project folder:
```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cp .env.example .env
# Windows: copy .env.example .env
python -m streamlit run app.py