#!/usr/bin/env python3
import os
import sys
import streamlit as st
from huggingface_hub import InferenceClient

# --------------------------------------------------------
# 1) Embedded proxy environment resets (user can modify)
# --------------------------------------------------------
os.environ["HTTP_PROXY"] = ""
os.environ["HTTPS_PROXY"] = ""
os.environ["ALL_PROXY"] = ""

# --------------------------------------------------------
# 2) Embedded HF token (NOT shown in UI)
# --------------------------------------------------------
HF_TOKEN = "HF_TOKEN"     

MODEL = "meta-llama/Llama-3.1-8B-Instruct"


def load_file(path):
    if not os.path.isfile(path):
        st.error(f"❌ File not found: {path}")
        st.stop()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# --------------------------------------------------------
# STREAMLIT UI (token hidden)
# --------------------------------------------------------
st.title("🔎 Safe AI Recon Analysis (LLaMA 3.1)")

# Create HF client silently (no UI field)
client = InferenceClient(token=HF_TOKEN)

# Temperature select
temperature = st.selectbox(
    "Select Temperature (response randomness):",
    [0.0, 0.3, 0.5, 0.7],
    index=1
)

# TXT file input
uploaded_file = st.file_uploader("Upload reconnaissance TXT file", type=["txt"])

txt_path = None
text = None

if uploaded_file:
    text = uploaded_file.read().decode("utf-8", errors="ignore")
    txt_path = uploaded_file.name
else:
    txt_path = st.text_input("Or enter path to reconnaissance TXT file:")
    if txt_path:
        try:
            text = load_file(txt_path)
        except Exception:
            pass

if not text:
    st.stop()

excerpt = text[:15000]

prompt = (
    "You are a cybersecurity AI assistant for defensive and ethical analysis.\n"
    "You must only perform vulnerability identification, safe exploitability inspection, "
    "and harmless staging validation suggestions. Never produce exploit code or payloads.\n\n"
    "Analyze the following reconnaissance scan results and provide:\n"
    "1. A summary of identified vulnerabilities or misconfigurations (defensive context only)\n"
    "2. A safe exploitability inspection — rank risks (High/Medium/Low)\n"
    "3. Recommended remediation steps for each issue\n"
    "4. Optional harmless staging validation tokens (inert strings) for lab verification\n\n"
    f"--- SCAN RESULTS START ---\n{excerpt}\n--- SCAN RESULTS END ---"
)

# Run analysis
if st.button("Run AI Recon Analysis"):
    st.info(f"⏳ Sending analysis request… (model={MODEL}, temperature={temperature})")

    try:
        resp = client.chat_completion(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
            temperature=temperature
        )
    except Exception as e:
        st.error(f"❌ Error calling Hugging Face API: {e}")
        st.stop()

    # extract content
    if hasattr(resp.choices[0].message, "content"):
        out = resp.choices[0].message.content
    else:
        out = str(resp)

    st.subheader("=== SAFE AI RECON ANALYSIS ===")
    st.write(out)

    out_file = (
        txt_path.rsplit(".", 1)[0] + "_ai_recon_analysis.txt"
        if txt_path else "ai_recon_analysis.txt"
    )

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(out)

    st.success(f"Analysis saved to: {out_file}")
    st.download_button("Download Analysis", data=out, file_name=out_file, mime="text/plain")
