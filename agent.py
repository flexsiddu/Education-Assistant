from model import initialize_model
from token_counter import count_total_tokens
from prompt import initialize_prompt
from langchain.agents import AgentExecutor, create_tool_calling_agent

llm, memory, tools = initialize_model()
system_prompt, prompt = initialize_prompt()

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=False,
)

def get_agent_response(agent_executor, question):
    response = agent_executor.invoke({"input": question})
    return response

# question = ""
# total_input_tokens = 0
# total_output_tokens = 0

# while question.lower() != "exit":
#     question = input("USER: ")
#     response = agent_executor.invoke({"input": question})
#     print("AI: ", response["output"])
#     input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens = count_total_tokens(question, system_prompt, response)
#     print(f"Input tokens: {input_tokens}\nOutput tokens: {output_tokens}")

# print(f"Total Input Tokens: {total_input_tokens}\nTotal Output Tokens: {total_output_tokens}\n")
