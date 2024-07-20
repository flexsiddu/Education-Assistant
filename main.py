import streamlit as st
from agent import get_agent_response, agent_executor
from prompt import initialize_prompt
from token_counter import count_total_tokens

st.title("Education Assistant")

question = st.text_input("Ask me anything:")
response = get_agent_response(agent_executor, question)
system_prompt, prompt = initialize_prompt()
input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens = count_total_tokens(question, system_prompt, response)

if st.button("Send"):
    st.write(response["output"])
    st.write(f"Input tokens: {input_tokens}\nOutput tokens: {output_tokens}")
    #st.write(f"Total Input Tokens Used Till Now: {total_input_tokens}\nTotal Output Tokens Used Till Now: {total_output_tokens}\n")
