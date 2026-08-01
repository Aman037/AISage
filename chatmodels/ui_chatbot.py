from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv
import streamlit as st

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

load_dotenv()

# -------------------------
# Sidebar
# -------------------------

st.set_page_config(
    page_title="AISage",
    page_icon="🤖",
    layout="wide"
)

st.sidebar.title("⚙️ Settings")

temperature = st.sidebar.slider(
    "Temperature",
    0.0,
    1.0,
    0.7,
    0.1
)

personality = st.sidebar.selectbox(

    "Choose Personality",

    [
        "Friendly",
        "Funny",
        "Strict Teacher"
    ]
)

clear = st.sidebar.button("🗑 Clear Chat")

st.sidebar.markdown("---")

st.sidebar.markdown("## 🤖 AISage")

st.sidebar.write("Built with:")

st.sidebar.write("• LangChain")

st.sidebar.write("• Mistral AI")

st.sidebar.write("• Streamlit")

# -------------------------
# Personality
# -------------------------

if personality == "Friendly":

    system_prompt = (
        "You are AISage, a friendly, intelligent AI assistant. "
        "Answer clearly, politely and accurately."
    )

elif personality == "Funny":

    system_prompt = (
        "You are AISage, a humorous AI assistant. "
        "Answer accurately while occasionally making light-hearted jokes."
    )

else:

    system_prompt = (
        "You are AISage, a strict but knowledgeable AI teacher. "
        "Explain concepts in a disciplined and educational way."
    )

# -------------------------
# Model
# -------------------------

model = ChatMistralAI(

    model="mistral-small-2506",

    temperature=temperature

)

# -------------------------
# Chat Initialization
# -------------------------

if clear or "messages" not in st.session_state:

    st.session_state.messages = [

        SystemMessage(content=system_prompt)

    ]

# -------------------------
# Title
# -------------------------

st.title("🤖 AISage")

st.caption("Your Intelligent AI Assistant")

# -------------------------
# Display Messages
# -------------------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):

            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):

            st.markdown(message.content)

# -------------------------
# Input
# -------------------------

prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append(

        HumanMessage(content=prompt)

    )

    with st.chat_message("user"):

        st.markdown(prompt)

    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(

        AIMessage(content=response.content)

    )

    with st.chat_message("assistant"):

        st.markdown(response.content)
        
        
st.divider()

st.caption(
    "AISage • Built using LangChain, Streamlit & Mistral AI"
)