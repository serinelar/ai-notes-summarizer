AI Notes Summarizer — extractive, local, LLM-free

Install:
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m nltk.downloader punkt  # one-time

Run:
streamlit run app.py

Usage:
1. Upload a PDF or TXT in the sidebar
2. Choose the file and summarization options
3. Click "Generate summary" then "Save summary to file"