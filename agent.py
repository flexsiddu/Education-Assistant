import os
from dotenv import load_dotenv
from model import initialize_model
from prompt import initialize_prompt
from langchain.agents import AgentExecutor, create_tool_calling_agent

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

llm, memory, tools = initialize_model()
system_prompt, prompt = initialize_prompt()

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=False,
    return_intermediate_steps=True,
)

def get_agent_response(agent_executor, question):
    response = agent_executor.invoke({"input": question})
    return response