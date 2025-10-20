# 📝 AI Text Summarizer

A lightweight Streamlit app that summarizes pasted text or fetched web articles using open-source Hugging Face models (e.g., `t5-small`).  
No API keys required. Works locally and on Streamlit Community Cloud.

**Features**
- Paste text or fetch an article by URL
- Choose summary length, tone, and output format (paragraphs/bullets)
- Fast first run with small models; swap to larger models for quality
- Dark theme and simple UI

**Tech**
- Python, Streamlit
- Hugging Face `transformers` + PyTorch
- Optional: `trafilatura` for URL content extraction

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
1. Push these files to a **public GitHub repo**.
2. In Streamlit Cloud, click **New app** and select the repo/branch.
3. Keep defaults (Python 3.11), deploy.
4. First run takes ~1–2 minutes to download the model.

🙌 Support My Work
If this project helped you or inspired you in any way, you can support me below.
Your support helps me continue learning and building smarter tools ❤️

Buy Me a Coffee
https://buymeacoffee.com/mzain161

## Notes
- URL mode uses **trafilatura** for article text extraction.
- For higher-quality (slower) summaries, change the model in `summarizer.py` to `facebook/bart-large-cnn`.
