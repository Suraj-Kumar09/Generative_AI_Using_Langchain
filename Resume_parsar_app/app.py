# -----------------------
# Installation:
# pip install langchain-openai langchain-google python-dotenv streamlit
# pip install -U langchain-community
# pip install pypdf docx2txt
# -----------------------

import os
import json
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai.llms import GoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.prompts import PromptTemplate
from google.api_core.exceptions import GoogleAPICallError, RetryError, DeadlineExceeded

# -----------------------
# Config / LLM
load_dotenv()

llm = GoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

PROMPT_TEMPLATE = """You are an Expert Resume Parser. Given the resume text, extract the following fields
and return a single valid JSON format:

{{
"Name": "",
"Email": "",
"Skills": [],
"Education": [],
"Experience": [],
"Certification": [],
"Language": []
}}

Rules:

* If any fields are not found set its value to "No Idea".
* Return only valid JSON (No extra commentary).
* Keep list fields (Skills, Education, Experience, Certification, Language) as arrays.
* Keep experiences/projects as array of short strings.

Resume text:
{text}
"""

prompt = PromptTemplate(template=PROMPT_TEMPLATE, input_variables=["text"])

# -----------------------
# Helpers
def load_resume_docs(uploaded_file):
    temp_path = f"temp_{uploaded_file.name}"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    if uploaded_file.name.endswith(".pdf"):
        loader = PyPDFLoader(temp_path)
    elif uploaded_file.name.endswith(".docx"):
        loader = Docx2txtLoader(temp_path)
    elif uploaded_file.name.endswith(".txt"):
        loader = TextLoader(temp_path)
    else:
        os.remove(temp_path)
        return None

    docs = loader.load()
    os.remove(temp_path)  # cleanup temp file
    return docs

# -----------------------
# Streamlit UI
def main():
    st.set_page_config(
        page_title="Resume Parser",
        page_icon="📄",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("📄 Resume Parser - LangChain + Google Gemini")

    uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx", "txt"])

    if uploaded_file:
        with st.spinner("Loading Resume..."):
            docs = load_resume_docs(uploaded_file)
        if not docs:
            st.error("Unsupported file type")
            return

        # Extract preview text (limited to first 4000 chars)
        preview_text = "\n\n".join([d.page_content for d in docs])[:4000]
        st.subheader("Extracted Text (Preview)")
        st.text_area("Preview", value=preview_text, height=200)
        
# -----------------------
# Run app
if __name__ == "__main__":
    main()
