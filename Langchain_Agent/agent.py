# agent.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType, Tool    # Ye process Agent Ko Initialize kiya aur agent type tools ko import kiya 
from langchain.memory import ConversationBufferMemory             # Ye chat ko memory me store rakhega


# Step 1 : Sare tools ko import kar rahe hai. Taki ham multi web search kar sake , youtube se search kar sake , new search kar sake.
from tools import (
    multi_web_search, 
    youtube_search,
    weather_search,
    news_search,
)

 
# ---------Step 2:--------------
#  API Keys
# -----------------------
GOOGLE_API_KEY =  "AIzaSyBBOkzd9cHr6f0_46ctUUf1JhqfZFyduhk"                 # free
OPENWEATHER_API_KEY = "open weather api key"       # free
NEWS_API_KEY = "news api key"                      # free

# ---------Step 3:--------------
# Setup LLM (Hame kaunn sa llm use karna hai)
# -----------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,   # Yaha .env file me jo GOOGLE_API_KEY save karke rakha hai usko fill karna hai.
    temperature=0.7,                 # make it a bit conversational
)

# ---------Step 4:--------------
# Wrap Tools (Agent ke liy jo bhi tools chahiy yaha us sare tools ka set krna hai.)
# -----------------------
tools = [
    Tool(
        name="MultiWebSearch",
        func=multi_web_search,
        description="Search DuckDuckGo, Wikipedia, and Arxiv together for information.",
    ),
    Tool(
        name="YouTubeSearch",
        func=youtube_search,
        description="Search YouTube for videos on a given topic.",
    ),
    Tool(
        name="WeatherSearch",
        func=lambda q: weather_search(q, OPENWEATHER_API_KEY),
        description="Get current weather information for a city/location.",
    ),
    Tool(
        name="NewsSearch",
        func=lambda q: news_search(q, NEWS_API_KEY),
        description="Fetch latest news for a given topic.",
    ),
]

# ----------Step 5:-------------
# Add Memory (Upar jo conversational Buffer Memory liya hai usko define kiya.)
# -----------------------
memory = ConversationBufferMemory(
    memory_key="chat_history", 
    return_messages=True
)

# ---------- Step 6:-------------
# Initialize Agent
# -----------------------
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,  # conversational agent type(yaha Agent Decide karega kaun sa agent use karna hai . based on user query)
    verbose=True,
    handle_parsing_errors=True,
    memory=memory,
)

# ----------Step 6:-------------
# Function for UI
# -----------------------
def get_agent_response(query: str) -> str:
    """Takes a user query and returns the agent's response."""
    try:
        return agent.run(query)
    except Exception as e:
        return f"Agent error: {e}"
