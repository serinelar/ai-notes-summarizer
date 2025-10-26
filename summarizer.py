# summarizer.py
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from typing import List, Tuple

def score_sentences_tfidf(sentences: List[str]) -> List[float]:
    """
    Compute TF-IDF weights and score sentences by sum of word TF-IDF.
    Returns list of scores aligned with sentences.
    """
    if not sentences:
        return []
    # vectorizer uses sentence-level documents to build vocab
    vect = TfidfVectorizer(stop_words="english", ngram_range=(1,2), max_df=0.9, min_df=1)
    X = vect.fit_transform(sentences)  # shape: (n_sentences, n_features)
    # score = sum of features for each sentence (proportional to importance)
    scores = np.asarray(X.sum(axis=1)).ravel().tolist()
    return scores

def summarize_text(text: str, num_sentences: int = 3) -> str:
    # naive sentence split: caller should supply cleaned sentences or we can split here
    from nltk.tokenize import sent_tokenize
    sents = sent_tokenize(text)
    sents = [s.strip() for s in sents if len(s.strip()) > 5]
    if not sents:
        return ""
    scores = score_sentences_tfidf(sents)
    # pick top indices preserving original order
    idxs = sorted(np.argsort(scores)[-num_sentences:].tolist())
    summary = " ".join([sents[i] for i in idxs])
    return summary

def summarize_by_sections(sections: List[Tuple[str,str]], num_sentences: int = 3):
    """
    sections: list of (title, text)
    returns list of (title, text, summary)
    """
    out = []
    for title, text in sections:
        summary = summarize_text(text, num_sentences=num_sentences)
        out.append((title, text, summary))
    return out