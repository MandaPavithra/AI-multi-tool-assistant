import streamlit as st
import requests
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Multi Tool Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CHAT STYLE UI ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161B22;
}

/* Buttons */
.stButton>button {
    background-color: #28a745;
    color: white;
    border-radius: 10px;
    border: none;
    font-size: 15px;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #218838;
}

/* Chat bubbles */
.user-msg {
    background-color: #2b313e;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
}

.bot-msg {
    background-color: #1f6feb;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
}

/* Title */
h1, h2, h3 {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🤖 AI MULTI TOOL ASSISTANT (PRO VERSION)")

# ---------------- SIDEBAR ----------------
tool = st.sidebar.selectbox(
    "📌 Choose Tool",
    [
        "💬 Chat Assistant",
        "🐍 Python Assistant",
        "🧠 General Knowledge",
        "🌦 Weather",
        "📰 News",
        "📊 Stock Price",
        "🌍 Wikipedia Search",
        "🧮 Calculator",
        "🌡 Temperature Converter"
    ]
)

# ==================================================
# CHAT ASSISTANT
# ==================================================
if tool == "💬 Chat Assistant":

    st.header("💬 Chat Assistant")

    msg = st.text_input("Type your message")

    if st.button("Send"):

        if msg:

            st.markdown(f"<div class='user-msg'>🧑 {msg}</div>", unsafe_allow_html=True)

            with st.spinner("Thinking..."):
                time.sleep(1)

            m = msg.lower()

            if "hello" in m:
                reply = "Hello! 👋 How can I help you today?"
            elif "python" in m:
                reply = "Python is used for AI, web development, automation."
            elif "ai" in m:
                reply = "AI helps machines think like humans."
            else:
                reply = "I am your assistant. Ask me about Python, AI, GK, or tools."

            st.markdown(f"<div class='bot-msg'>🤖 {reply}</div>", unsafe_allow_html=True)

# ==================================================
# PYTHON ASSISTANT
# ==================================================
elif tool == "🐍 Python Assistant":

    st.header("🐍 Python Assistant")

    q = st.text_area("Ask Python Question")

    if st.button("Get Answer"):

        if not q:
            st.warning("Enter a question")

        else:
            ql = q.lower()

            st.markdown(f"<div class='user-msg'>🧑 {q}</div>", unsafe_allow_html=True)

            with st.spinner("Generating answer..."):
                time.sleep(1)

            if "loop" in ql:
                ans = """Loops repeat code.

Example:
for i in range(5):
    print(i)"""

            elif "function" in ql:
                ans = """Functions reuse code.

def greet(name):
    return "Hello " + name"""

            elif "class" in ql or "oop" in ql:
                ans = """OOP uses classes:

class Student:
    def __init__(self, name):
        self.name = name"""

            else:
                ans = "Ask about loops, functions, OOP, lists, file handling."

            st.markdown(f"<div class='bot-msg'>🤖 {ans}</div>", unsafe_allow_html=True)

# ==================================================
# GENERAL KNOWLEDGE
# ==================================================
elif tool == "🧠 General Knowledge":

    st.header("🧠 General Knowledge")

    q = st.text_input("Ask GK Question")

    if st.button("Get Answer"):

        if q:

            st.markdown(f"<div class='user-msg'>🧑 {q}</div>", unsafe_allow_html=True)

            ql = q.lower()

            if "capital of india" in ql:
                ans = "New Delhi"
            elif "largest planet" in ql:
                ans = "Jupiter"
            elif "national bird" in ql:
                ans = "Peacock"
            else:
                ans = "Ask about capitals, planets, history, science."

            st.markdown(f"<div class='bot-msg'>🤖 {ans}</div>", unsafe_allow_html=True)

# ==================================================
# WEATHER API
# ==================================================
elif tool == "🌦 Weather":

    st.header("🌦 Weather Checker")

    city = st.text_input("Enter City")

    if st.button("Get Weather"):

        if city:
            with st.spinner("Fetching weather..."):
                res = requests.get(f"https://wttr.in/{city}?format=3")
                st.success(res.text)

# ==================================================
# NEWS API (NO KEY VERSION)
# ==================================================
elif tool == "📰 News":

    st.header("📰 Latest News")

    if st.button("Get News"):

        with st.spinner("Loading news..."):
            url = "https://inshorts.deta.dev/news?category=technology"
            res = requests.get(url).json()

            for i in res["data"][:5]:
                st.markdown(f"### {i['title']}")
                st.write(i["content"])

# ==================================================
# STOCK PRICE
# ==================================================
elif tool == "📊 Stock Price":

    st.header("📊 Stock Checker")

    stock = st.text_input("Enter Stock Symbol (e.g. AAPL, TSLA)")

    if st.button("Get Price"):

        try:
            url = f"https://query1.finance.yahoo.com/v7/finance/quote?symbols={stock}"
            res = requests.get(url).json()

            price = res['quoteResponse']['result'][0]['regularMarketPrice']

            st.success(f"{stock} Price: {price}")

        except:
            st.error("Invalid stock symbol")

# ==================================================
# WIKIPEDIA SEARCH
# ==================================================
elif tool == "🌍 Wikipedia Search":

    st.header("🌍 Wikipedia Search")

    query = st.text_input("Search Topic")

    if st.button("Search"):

        if query:
            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
            res = requests.get(url).json()

            st.subheader(res["title"])
            st.write(res["extract"])

# ==================================================
# CALCULATOR
# ==================================================
elif tool == "🧮 Calculator":

    st.header("Calculator")

    exp = st.text_input("Expression")

    if st.button("Calculate"):
        try:
            st.success(eval(exp))
        except:
            st.error("Invalid")

# ==================================================
# TEMPERATURE
# ==================================================
elif tool == "🌡 Temperature Converter":

    st.header("Temperature Converter")

    t = st.number_input("Enter Temperature")

    opt = st.selectbox("Type", ["C to F", "F to C"])

    if st.button("Convert"):
        if opt == "C to F":
            st.success((t * 9/5) + 32)
        else:
            st.success((t - 32) * 5/9)