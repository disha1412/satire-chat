Hello , 
making a Satirical conversation chatbot
# Satire Chat — Gemini CLI + Streamlit + Chainlit

1. Create & activate venv:
   source .venv/bin/activate  
   .\.venv\Scripts\activate

2. Install:
   pip install -r requirements.txt

3. Make sure Gemini CLI is installed and on your PATH.
   Example quick-check:
     gemini --version
   If not installed, follow Gemini CLI docs: https://github.com/google-gemini/gemini-cli
   (Non-interactive usage example: `gemini -m "gemini-2.5-pro" -p "Hello"`). :contentReference[oaicite:3]{index=3}

4. Copy `.env.example` to `.env` and edit if necessary.

5. Run Streamlit (main chat UI):
   streamlit run streamlit_app.py

6. In another terminal, run Chainlit (moderation/inspector):
   chainlit run chainlit_app.py

7. Use VS Code: open folder, run Streamlit from Run/Terminal, view the UI at http://localhost:8501.
