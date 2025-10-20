from typing import List
from dataclasses import dataclass
import re

from transformers import pipeline, AutoTokenizer

@dataclass
class ModelConfig:

    model_name: str = "sshleifer/distilbart-cnn-12-6"
    device: int = -1  # CPU by default

# Cache objects across streamlit reruns via global module state
_SUMMARIZER = None
_TOKENIZER = None

def _get_summarizer():
    global _SUMMARIZER, _TOKENIZER
    if _SUMMARIZER is None or _TOKENIZER is None:
        _TOKENIZER = AutoTokenizer.from_pretrained(ModelConfig.model_name, use_fast=True)
        _SUMMARIZER = pipeline("summarization", model=ModelConfig.model_name, tokenizer=_TOKENIZER, device=ModelConfig.device)
    return _SUMMARIZER, _TOKENIZER

def _chunks_by_tokens(text: str, tokenizer, max_tokens: int = 900, overlap: int = 50):
    tokens = tokenizer.encode(text, add_special_tokens=False)
    start = 0
    while start < len(tokens):
        end = min(start + max_tokens, len(tokens))
        yield tokenizer.decode(tokens[start:end], skip_special_tokens=True)
        start = max(0, end - overlap)

def _length_to_limits(length_choice: str):
    if length_choice == "1 paragraph":
        return 160, 60
    if length_choice == "3–5 bullets":
        return 140, 50
    if length_choice == "10 bullets":
        return 200, 80
    if length_choice == "Executive summary":
        return 220, 90
    return 160, 60

def _apply_tone(text: str, tone: str):
    # Lightweight heuristics (no LLM). Keep it subtle.
    if tone == "professional":
        text = re.sub(r"\b(can't|won't|don't)\b", lambda m: {"can't":"cannot","won't":"will not","don't":"do not"}[m.group(1)], text, flags=re.I)
    elif tone == "casual":
        text = text.replace("however", "but").replace("therefore", "so")
    elif tone == "technical":
        text = text.replace("very", "").replace("really", "")
    return text

def _to_bullets(text: str, n: int = 5, with_actions: bool = False):
    # Split to sentences and keep top N-ish (first N is a decent heuristic post-summarization)
    sents = re.split(r'(?<=[.!?])\s+', text.strip())
    sents = [s.strip() for s in sents if s.strip()]
    picked = sents[:n] if len(sents) >= n else sents
    bullets = "\n".join([f"- {s}" for s in picked])
    if with_actions:
        bullets += "\n\n**Action items**\n" + "\n".join([f"- [ ] {s}" for s in picked[:max(1, min(3, len(picked)))]])
    return bullets

def summarize(content: str, length: str = "1 paragraph", tone: str = "neutral", fmt: str = "paragraphs") -> str:
    summarizer, tokenizer = _get_summarizer()
    max_len, min_len = _length_to_limits(length)

    # Chunk long inputs
    chunks = list(_chunks_by_tokens(content, tokenizer, max_tokens=900, overlap=50))
    partials = []
    for ch in chunks:
        out = summarizer(ch, max_length=max_len, min_length=min_len)[0]["summary_text"]
        partials.append(out)
    combined = " ".join(partials)

    # Final pass for coherence if there were multiple chunks
    if len(partials) > 1:
        combined = summarizer(combined, max_length=max_len+40, min_length=min_len)[0]["summary_text"]

    combined = _apply_tone(combined, tone)

    if fmt == "paragraphs":
        return combined
    if fmt == "bullets":
        # map length to count
        n = 5 if "3–5" in length else (10 if "10" in length else 6)
        return _to_bullets(combined, n=n, with_actions=False)
    if fmt == "bullets + action items":
        n = 5 if "3–5" in length else (10 if "10" in length else 6)
        return _to_bullets(combined, n=n, with_actions=True)
    return combined
