# AI Text Summarizer (Streamlit)

A minimal Streamlit app with tabs ("Paste Text", "Paste URL", "About") and a dark theme.
Uses an open-source BART summarizer—no API key required.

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

## Notes
- URL mode uses **trafilatura** for article text extraction.
- For higher-quality (slower) summaries, change the model in `summarizer.py` to `facebook/bart-large-cnn`.
