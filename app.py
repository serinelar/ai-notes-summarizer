# app.py
import streamlit as st
import os
from ingest import load_and_split
from summarizer import summarize_text, summarize_by_sections
from utils import ensure_dirs, save_summary

ensure_dirs()

st.set_page_config(page_title="AI Notes Summarizer", layout="wide")
st.title("📝 AI Notes Summarizer — Extractive, Local, LLM-Free")

st.sidebar.header("Upload / Ingest")
uploaded = st.sidebar.file_uploader("Upload PDF or TXT", type=["pdf", "txt"], accept_multiple_files=True)
if st.sidebar.button("Ingest uploaded files"):
    if not uploaded:
        st.sidebar.warning("Choose one or more files first.")
    else:
        out = []
        for f in uploaded:
            dest = os.path.join("data", f.name)
            with open(dest, "wb") as out_f:
                out_f.write(f.read())
            out.append(f.name)
        st.sidebar.success(f"Saved {len(out)} file(s): {', '.join(out)}")

st.sidebar.markdown("---")
st.sidebar.header("Summarize Options")
method = st.sidebar.selectbox("Method", ["Top-k TF-IDF sentences"])
num_sentences = st.sidebar.slider("Number of sentences in summary", 1, 10, 3)
section_mode = st.sidebar.checkbox("Show per-section summaries", value=False)
source_file = st.sidebar.selectbox("Choose file to summarize (data/)", ["-- none --"] + sorted(os.listdir("data") if os.path.exists("data") else []))

st.markdown("### Preview / Summarize")

if source_file == "-- none --":
    st.info("Upload files in the sidebar then choose one here.")
else:
    path = os.path.join("data", source_file)
    full_text, sections = load_and_split(path)

    st.subheader(f"Document: {source_file}")
    st.write(f"Total characters: {len(full_text)} — Sections found: {len(sections)}")

    with st.expander("Preview document (first 1000 chars)"):
        st.text(full_text[:1000] + ("..." if len(full_text) > 1000 else ""))

    if st.button("Generate summary"):
        if section_mode:
            results = summarize_by_sections(sections, num_sentences=num_sentences)
            st.markdown("#### Section summaries")
            for i, (title, sec_text, summary) in enumerate(results):
                st.markdown(f"**Section {i+1} — {title[:60]}**")
                st.write(summary)
                st.markdown("---")
            full_summary = "\n\n".join([s for _,_,s in results])
        else:
            summary = summarize_text(full_text, num_sentences=num_sentences)
            st.markdown("#### Summary")
            st.write(summary)
            full_summary = summary

        if st.button("Save summary to file"):
            outpath = save_summary(source_file, full_summary)
            st.success(f"Saved summary to {outpath}")