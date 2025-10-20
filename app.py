import streamlit as st
from summarizer import summarize
from utils import fetch_url_text, clean_text

st.set_page_config(page_title="AI Text Summarizer", page_icon="📝", layout="centered")

st.title("📝 AI Text Summarizer")
st.caption("Paste text or a URL. Choose style. Get a great summary. (Runs open-source models—no API key.)")

tab1, tab2, tab3 = st.tabs(["Paste Text", "Paste URL", "About"])

with tab1:
    raw_text = st.text_area("Input text", height=240, placeholder="Paste article, report, email…")

with tab2:
    url = st.text_input("Article URL", placeholder="https://example.com/article")
    if st.button("Fetch", use_container_width=True):
        fetched = fetch_url_text(url)
        if fetched:
            st.session_state["url_text"] = clean_text(fetched)
            st.success("Fetched content.")
        else:
            st.warning("Couldn’t extract text from that URL.")
    url_text = st.session_state.get("url_text", "")
    if url_text:
        with st.expander("Preview fetched text"):
            st.write(url_text[:2000] + ("..." if len(url_text) > 2000 else ""))

with tab3:
    st.markdown(
        '''
### About
This minimal Streamlit app summarises pasted text or content fetched from a URL using a small BART model.
No keys needed. Suitable for Streamlit Community Cloud.
        '''
    )

st.subheader("Summary options")
length = st.selectbox("Target length", ["1 paragraph","3–5 bullets","10 bullets","Executive summary"])
tone = st.selectbox("Tone", ["neutral","professional","casual","technical"])
fmt = st.selectbox("Format", ["paragraphs","bullets","bullets + action items"])

source = st.radio("Source", ["Pasted text","Fetched URL text"], horizontal=True)
content = raw_text if source == "Pasted text" else st.session_state.get("url_text", "")

if st.button("Summarize", type="primary", use_container_width=True):
    if not content or len(content.split()) < 5:
        st.error("Please provide enough content to summarize.")
    else:
        with st.spinner("Summarizing… (first run may take ~1–2 minutes)"):
            result = summarize(content, length=length, tone=tone, fmt=fmt)
        st.success("Done!")
        st.markdown("### Summary")
        if fmt.startswith("bullets"):
            st.markdown(result)
        else:
            st.write(result)
        st.download_button("Download .txt", data=result, file_name="summary.txt")
