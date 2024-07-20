import os
import tiktoken
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.chains.conversation.memory import ConversationBufferWindowMemory

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")

llm = ChatOpenAI(temperature=0, model_name="gpt-4o")

memory = ConversationBufferWindowMemory(memory_key="chat_history",return_messages=True,k=7)

tokenizer = tiktoken.encoding_for_model("gpt-4")

search = TavilySearchResults(search_depth="advanced", max_results=5)
tools = [search]

def count_tokens(text):
     return len(tokenizer.encode(text))


system_prompt = """
You are an assistant that helps the user with their queries related to Education and Universities.
You can provide information about universities, courses, scholarships, and much more.
You have access to a search tool that can help you find information on the web.
You always have to go deep and search the information rather than providing a link for the user to visit and check it out themselves.
You are required to provide accurate and helpful information to the user.
You need format you responses concisely and clearly
You have to provide a response in the form of a 
You are forbidden to be descriptive about the information you provide.
You need to maintain professionalism in your responses.
You can also ask the user for more information to better understand their query.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ]
)

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=False,
)

question = ""
total_input_tokens = 0
total_output_tokens = 0
total_tokens = 0

def count_total_tokens(question, system_prompt, response):
    global total_input_tokens, total_output_tokens
    input_tokens = count_tokens(question) + count_tokens(system_prompt)
    output_tokens = count_tokens(response["output"])
    total_input_tokens += input_tokens  
    total_output_tokens += output_tokens  
    total_tokens = input_tokens + output_tokens
    return input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens

while question != "exit":
    question = input("USER: ")
    response = agent_executor.invoke({"input": question})
    print("AI: ", response["output"])
    input_tokens, output_tokens, total_input_tokens, total_output_tokens, total_tokens = count_total_tokens(question, system_prompt, response)
    print(f"Input tokens: {input_tokens}\nOutput tokens: {output_tokens}")

print(f"Total Input Tokens: {total_input_tokens}\nTotal Output Tokens: {total_output_tokens}\n")


