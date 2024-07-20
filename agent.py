from model import initialize_model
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

