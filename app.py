from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from agent import StudyAgent

load_dotenv(Path(__file__).with_name(".env"))
load_dotenv()

st.set_page_config(page_title="AI Study Assistant", page_icon="🎓", layout="wide")
st.title("🎓 AI Study Assistant Agent")
st.caption("Ask questions, summarize notes, generate quizzes, and chat with your PDFs.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Gemini API key", type="password",
                            help="Your key is used only for this app session. You can also set GEMINI_API_KEY in .env.")
    st.info("Keep your API key private. Do not upload it to GitHub.")
    st.divider()
    st.subheader("Study tools")
    st.write("- Ask questions")
    st.write("- Make short notes")
    st.write("- Generate MCQs")
    st.write("- Ask questions about a PDF")

if "agent" not in st.session_state:
    st.session_state.agent = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

uploaded = st.file_uploader("Upload a PDF (optional)", type=["pdf"])
if uploaded:
    try:
        from pypdf import PdfReader
        import io
        reader = PdfReader(io.BytesIO(uploaded.getvalue()))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        st.session_state.pdf_text = text[:50000]
        st.success(f"PDF loaded: {len(reader.pages)} page(s).")
        if not st.session_state.pdf_text.strip():
            st.warning("No selectable text found. This PDF may be scanned; OCR is not included.")
    except Exception as exc:
        error = f"Could not read PDF: {exc}"
        st.error(error)
else:
    st.session_state.pdf_text = ""

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask a study question, request notes, or generate a quiz...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        agent = StudyAgent(api_key=api_key or None)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = agent.respond(
                    prompt=prompt,
                    pdf_text=st.session_state.pdf_text,
                    history=st.session_state.messages[:-1],
                )
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
    except Exception as exc:
        error = f"Something went wrong: {exc}"
        st.error(error)

if st.session_state.messages:
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
