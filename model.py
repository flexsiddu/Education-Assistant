import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.chains.conversation.memory import ConversationBufferWindowMemory

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")

def initialize_model():
    llm = ChatOpenAI(temperature=0, model_name="gpt-4o")
    memory = ConversationBufferWindowMemory(memory_key="chat_history",return_messages=True,k=7)
    search = TavilySearchResults(search_depth="advanced", max_results=5)
    tools = [search]
    return llm, memory, tools