# utils.py
import os
from datetime import datetime

def ensure_dirs():
    os.makedirs("data", exist_ok=True)
    os.makedirs("data/summaries", exist_ok=True)

def save_summary(source_filename: str, summary_text: str) -> str:
    base = os.path.splitext(source_filename)[0]
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    outname = f"{base}_summary_{ts}.txt"
    outpath = os.path.join("data", "summaries", outname)
    with open(outpath, "w", encoding="utf-8") as f:
        f.write(summary_text)
    return outpath
