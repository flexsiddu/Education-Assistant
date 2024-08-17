import streamlit as st
import os
from dotenv import load_dotenv
from agent import get_agent_response, agent_executor
from prompt import initialize_prompt

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

st.title("Education Assistant")

with st.form(key='user_query_form'):
    question = st.text_input("Ask me anything:")
    submit_button = st.form_submit_button(label='Send')

if submit_button:
    with st.spinner("Processing..."):
        response = get_agent_response(agent_executor, question)
        system_prompt, prompt = initialize_prompt()

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Response")
        st.write(response["output"])
