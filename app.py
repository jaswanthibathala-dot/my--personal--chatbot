import streamlit as st
import google.generativeai as genai

# Streamlit secrets nunchi automatic ga API key read avuthundi
if "GEMINI_API_KEY" in st.secrets:
    API_KEY = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=API_KEY)
else:
    st.error("API Key missing! Please configure it in Streamlit secrets.")

st.title("My Personal Chatbot 🤖")

# Session state low messages initialize chesthunnam
if "messages" not in st.session_state:
    st.session_state.messages = []

# Paatha chat messages screen meedha chupisthundhi
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User nunchi input teesukuntundi
if prompt := st.chat_input("Adagandi, nenu cheptha..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    try:
        # Gemini model ni call chesthunnam
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
    except Exception as e:
        st.error(f"Error: {e}")
