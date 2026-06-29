import streamlit as st
import requests
from core.config import config
from google import genai
from groq import Groq

def run_llm(provider,model_name,messages,max_tokens=500):

    if provider=="Groq":
        client=Groq(api_key=config.GROQ_API_KEY)
    else:
        client=genai.client(api_key=config.GOOGLE_API_KEY)
        
    if provider =="Google":
        return client.models.generate_content(
            model=model_name,
            contents=[message["content"] for message in messages]
        ).text
    else:
        return client.chat.completions.create(
            model=model_name,
            messages=messages,
            max_completion_tokens=max_tokens
        ).choices[0].message.content

with st.sidebar:
    st.title("Settings")

    provider=st.selectbox("Provider",["Groq","Google"])
    if provider == "Google":
        model_name=st.selectbox("Model",["gemini-2.5-flash"])
    else:
        model_name=st.selectbox("Model",["llama-3.3-70b-versatile "])
    
# Store the provider and model name in session state
    st.session_state.provider=provider
    st.session_state.model_name=model_name

if "messages" not in st.session_state:
    st.session_state.messages=[{"role":"assistant","content":"Hello! How can I help you today?"}]
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
if prompt:=st.chat_input("Hello! how can I help you today?"):
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        output=run_llm(st.session_state.provider,st.session_state.model_name,st.session_state.messages)
        response_data=output
        answer=response_data
        st.write(answer)
    st.session_state.messages.append({"role":"assistant","content":answer})