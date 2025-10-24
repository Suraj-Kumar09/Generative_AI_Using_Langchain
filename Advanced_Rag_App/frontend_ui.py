
import streamlit as st
# from langchain_google_genai import ChatGoogleGenerativeAI
from backend_rag import process_files, ask_question, load_conversation_history   #( File Process, Ask Questions , Load conversational History section ko load kiya)


# Set Even Loop  (This code will Handle Error)
import asyncio
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

st.set_page_config(page_title="Advance Rag", layout="wide")
st.title("📄 Advance Rag (Chat with Suraj and ask information within your Files)   ")

# Sidebar for file upload and settings (sidebanaya jisme file upload system and chunks size , chunks overlap and document to retrive per query Name ka ek sections bnayenge)
st.sidebar.header("Configuration")
uploaded_files = st.sidebar.file_uploader(
    "Upload your documents (PDF, CSV, TXT , Docx)", 
    type=["pdf", "csv", "txt","docx"],
    accept_multiple_files=True
)

# upar Jo bhi Section Banya hai uska all information define krna hoga .
chunk_size = st.sidebar.number_input("Chunk Size", min_value=200, max_value=2000, value=1000, step=100)
chunk_overlap = st.sidebar.number_input("Chunk Overlap", min_value=0, max_value=500, value=100, step=10)
top_k = st.sidebar.number_input("Documents to Retrieve per Query", min_value=1, max_value=10, value=3)

if st.sidebar.button("Submit & Process"):
    if uploaded_files:
        with st.spinner("🔄 Processing documents... Please wait"):
            process_files(uploaded_files, chunk_size, chunk_overlap)
        st.success("✅ Documents processed and stored in local vector DB")
    else:
        st.warning("⚠️ Please upload at least one document.")

# Main Chat UI (Main sections jisme user llm se Questions ans Puchega)
st.subheader("💬 Ask a Question")
query = st.text_input("Enter your question here")


# Questions Ask ke bad ASK BUTTOM par push karega.
if st.button("Ask"):
    if query:
        with st.spinner("🤔 Finding the best answer..."):  # Documents upload karne ke bad main section me upload karne liy spinner use kiya taki user llm ki help se ques. puch sake
            answer, sources = ask_question(query, top_k)
        st.markdown(f"**Answer:** {answer}")

        st.write("### Sources")
        for src in sources:
            st.json(src)
    else:
        st.warning("⚠️ Please enter a question.")

# Conversation history 
st.write("### Conversation History")
history = load_conversation_history()
st.json(history)
