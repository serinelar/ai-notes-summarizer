# ingest.py
import pdfplumber
import os
import re
from typing import Tuple, List
import nltk

# ensure punkt is available
try:
    nltk.data.find("tokenizers/punkt")
except Exception:
    nltk.download("punkt")

from nltk.tokenize import sent_tokenize

def load_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def load_pdf(path: str) -> str:
    text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text.append(page_text)
    return "\n".join(text)

def clean_text(s: str) -> str:
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def split_into_sentences(text: str) -> List[str]:
    sents = sent_tokenize(text)
    sents = [clean_text(s) for s in sents if len(s.strip()) > 5]
    return sents

def load_and_split(path: str) -> Tuple[str, List[str]]:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        text = load_pdf(path)
    else:
        text = load_txt(path)
    text = clean_text(text)
    sentences = split_into_sentences(text)
    # simple heuristic: split into sections by headings (newlines with uppercase)
    sections = []
    parts = text.split("\n\n")
    for p in parts:
        p_clean = p.strip()
        if len(p_clean) < 50:
            continue
        title = p_clean.split("\n")[0][:80]
        sections.append((title, p_clean))
    # fallback: if no sections, make one
    if not sections:
        sections = [("Full Document", text)]
    return text, sections