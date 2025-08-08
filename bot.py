import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.7
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SystemMessage(content="You are a helpful AI assistant")]
    st.session_state.display_history = []  

st.title("🤖 CHATBOT USING LANGCHAIN")

# Input box at bottom
user_input = st.chat_input("Type your message...")

# When user submits a message
if user_input:
    # Add user input to chat history
    st.session_state.chat_history.append(HumanMessage(content=user_input))

    # Get model response
    response = model.invoke(st.session_state.chat_history)

    # Add AI response to chat history
    st.session_state.chat_history.append(AIMessage(content=response.content))

    # Track visible messages
    st.session_state.display_history.append(("user", user_input))
    st.session_state.display_history.append(("assistant", response.content))

# Display conversation
for role, msg in st.session_state.display_history:
    st.chat_message(role).markdown(msg)
