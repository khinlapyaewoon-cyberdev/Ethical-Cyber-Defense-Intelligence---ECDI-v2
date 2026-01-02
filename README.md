# 🔒 Ethical Cyber Defense Intelligence (ECDI) v2
***Tool Completion Date*** December 2025

**Defensive Recon + LLaMA 3.1 Analysis Streamlit App**

ECDI v2 is a **defensive-only cybersecurity intelligence tool** designed to analyze reconnaissance `.txt` files, identify potential security weaknesses, and generate **AI-assisted remediation and defensive next steps** — all **without generating exploits, payloads, or offensive techniques**.

> ⚠️ **Warning:** Use only on systems you own or are explicitly authorized to test.

---

## 🧠 Features

- **Defensive Recon Analysis**: Identify vulnerability indicators, misconfigurations, weak security practices, exposed services, and metadata.
- **Safe Exploitability Inspection**: Risk ranking (**High / Medium / Low**) without weaponization or exploitation logic.
- **LLaMA 3.1 Integration**: AI-powered defensive reasoning using `meta-llama/Llama-3.1-8B-Instruct`.
- **Temperature Control**: Adjustable AI response randomness.
- **Hidden Hugging Face Token**: Securely embedded token, never exposed in UI.
- **Dual Input Support**: Upload `.txt` file or provide a local file path.
- **Streamlit Dashboard**: Interactive interface with readable, categorized findings.
- **Automatic Report Export**: Full defensive analysis downloadable as `.txt`.

---

## ⚙️ Installation

pip install streamlit huggingface_hub

---

## ▶️ Usage

streamlit run app.py

Upload a reconnaissance `.txt` file  
or enter a local `.txt` file path  

Select AI temperature level  

Click **Run AI Recon Analysis**  

Review findings, risk ranking, and remediation  

Download the professional `.txt` report  

---

## 🔍 Detection Categories

Vulnerability Indicators  
Misconfigurations, weak security practices, exposed services  

Risk Classification  
High / Medium / Low (defensive context only)  

Remediation & Hardening  
Secure configuration and best-practice guidance  

Harmless Validation Tokens  
Inert strings for lab or staging verification  

Source Evidence  
Contextual evidence extracted from recon data  

---

## 🧩 How It Works?

Recon TXT File  
↓  
Text Ingestion & Preprocessing  
↓  
Guardrailed Defensive AI Prompt  
↓  
LLaMA 3.1 Risk & Remediation Reasoning  
↓  
Streamlit Dashboard  
↓  
TXT Report Export  

---

## 👤 Author

Khin La Pyae Woon  
AI-Enhanced Ethical Hacking | Cyber Defense | Digital Forensics | Analyze | Developing

Portfolio: https://khinlapyaewoon-cyberdev.vercel.app  
LinkedIn: www.linkedin.com/in/khin-la-pyae-woon-ba59183a2  
WhatsApp: https://wa.me/qr/MJYX74CQ5VA4D1  

---

## 📜 License & Ethics

This tool is released **strictly for educational, defensive, and research purposes only**.  
Any **offensive, exploitative, or unauthorized usage is strictly prohibited**.  

ECDI v2 is designed to **analyze, educate, and strengthen defensive security posture — never to attack**.

