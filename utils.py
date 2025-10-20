import re
from typing import Optional

def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def fetch_url_text(url: str) -> Optional[str]:
    try:
        import trafilatura
        if not re.match(r"^https?://", url or "", re.I):
            return None
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return None
        extracted = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
        return extracted
    except Exception:
        return None
