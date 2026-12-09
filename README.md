# AI Study Assistant Agent

A beginner-friendly web-based AI study assistant built with Python, Streamlit, and Google's Gemini API.

## Features
- Chat with an AI study assistant
- Explain concepts in simple language
- Create short revision notes
- Generate practice MCQs
- Upload a text-based PDF and ask questions about its content
- Keeps chat history during the current browser session

## Requirements
- Python 3.10 or newer
- VS Code
- A Gemini API key from Google AI Studio

## Setup on Windows 10/11

Open this folder in VS Code, then open Terminal.

### 1. Create and activate a virtual environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 2. Install packages

```powershell
python -m pip install -r requirements.txt
```

### 3. Add your API key

- Open `.env.example`.
- Make a copy named `.env` in the same folder.
- Put your Gemini API key after `GEMINI_API_KEY=`.
- Do not share the key or commit `.env` to GitHub.

You can obtain a key through Google AI Studio: https://aistudio.google.com/

### 4. Run the app

```powershell
streamlit run app.py
```

Streamlit will show a local URL, usually http://localhost:8501.

## How to use
1. Enter a question in the chat box.
2. Ask for notes or a quiz in ordinary language.
3. Optionally upload a text-based PDF, then ask questions about it.
4. Use the Clear chat button to reset the current conversation.

## Important limitations
- The app requires internet access and a working Gemini API key.
- API quotas, model availability, and billing terms depend on your Google account and current Google AI Studio terms.
- PDF support extracts selectable text only. Scanned PDFs need OCR, which is not included.
- This is an educational starter project, not an autonomous system that can safely perform arbitrary actions.
- Do not upload confidential or sensitive documents.

## Project structure

```text
AI-Study-Agent/
├── app.py
├── agent.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── uploads/
```
