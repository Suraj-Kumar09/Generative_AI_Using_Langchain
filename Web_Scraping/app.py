import streamlit as st
from langchain_community.document_loaders import UnstructuredURLLoader, SeleniumURLLoader, WebBaseLoader

# ---------------- USER AGENTS LIST ----------------
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/117.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 12; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Mobile Safari/537.36",
]

# ---------------- STREAMLIT PAGE CONFIG ----------------
st.set_page_config(page_title='Web Scraper', layout='wide')

# ---------------- ADD INLINE CSS ----------------
st.markdown("""
<style>
/* Main Header */
.main-header {
    font-size: 3rem;
    font-weight: bold;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
/* Sub Header */
.sub-header {
    font-size: 1.5rem;
    color: #333;
    margin-top: 2rem;
}
/* Sidebar padding */
.sidebar .sidebar-content {
    padding: 1rem;
}
/* Buttons */
.stButton > button {
    background-color: #1f77b4;
    color: white;
    border-radius: 0.5rem;
    padding: 0.5rem 1rem;
    font-weight: bold;
}
/* Text Input Fields */
.stTextInput > div > div > input {
    border-radius: 0.5rem;
    border: 1px solid #ddd;
}
/* Expander Header */
.stExpander > div > label {
    font-weight: bold;
    color: #1f77b4;
}
/* Preview Box */
.preview-box {
    background-color: black;
    padding: 12px;
    border-radius: 8px;
    box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
    font-family: "Segoe UI", sans-serif;
    line-height: 1.5;
    margin-bottom: 1rem;
}
/* Full Content Box */
.full-text-box {
    background-color: black;
    padding: 12px;
    border-radius: 8px;
    box-shadow: 1px 1px 6px rgba(0,0,0,0.1);
    line-height: 1.5;
    font-size: 14px;
}
/* Download Buttons */
.stDownloadButton>button {
    background-color: #4CAF50;
    color: white;
    font-weight: bold;
    border-radius: 6px;
    padding: 8px 16px;
    margin-top: 10px;
}
.stDownloadButton>button:hover {
    background-color: #45a049;
}
/* Footer */
.footer-text {
    text-align: center;
    color: #888;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<h1 class="main-header">🌐 LangChain Web Scraper By Suraj Kumar</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Extract content from websites using LangChain loaders. Choose a scraper and user agent.</p>', unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
# SideBar Banay Jisme two options diy . (one is screaper Choice and Another is User Agent type )
st.sidebar.title("⚙️ Scraper Options")
scraper_choice = st.sidebar.selectbox("Choose Scraper",("Unstructured Loader", "Selenium Loader", "WebBase Loader"))
user_agent = st.sidebar.selectbox("Choose User Agent", USER_AGENTS)

# ---------------- MAIN AREA ----------------
url = st.text_input("Enter a Website URL:")

if st.button("🚀 Scrape Now"):
    with st.spinner("Scraping Contents..."):
        if not url:
            st.error("Please enter a valid URL")
        else:
            try:
                docs = []
                if scraper_choice == "Unstructured Loader":
                    loader = UnstructuredURLLoader(urls=[url], headers={"User-Agent": user_agent})
                    docs = loader.load()
                elif scraper_choice == "Selenium Loader":
                    loader = SeleniumURLLoader(urls=[url], headless=False, browser='chrome')
                    docs = loader.load()
                elif scraper_choice == "WebBase Loader":
                    loader = WebBaseLoader(url, header_template={"User-Agent": user_agent})
                    docs = loader.load()

                # Display output
                if docs:
                    full_text = "\n\n".join([doc.page_content for doc in docs])

                    # Snippet Preview
                    st.subheader("📌 Snippet Preview:")
                    st.markdown(f'<div class="preview-box">{full_text[:1000]}{"..." if len(full_text)>1000 else ""}</div>', unsafe_allow_html=True)

                    # View All + Copy
                    st.subheader("📖 Full Content:")
                    with st.expander("Click to View Full Text"):
                        st.markdown(f'<div class="full-text-box">{full_text}</div>', unsafe_allow_html=True)
                        st.download_button("📋 Copy/Download Text", full_text, file_name="scraped_content.txt")

                else:
                    st.warning("⚠️ No content extracted. Try another scraper or user-agent.")

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# ---------------- FOOTER ----------------
st.markdown('<p class="footer-text">Built with ❤️ using Streamlit & LangChain | For educational purposes only.</p>', unsafe_allow_html=True)
