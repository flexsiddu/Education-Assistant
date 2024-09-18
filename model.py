import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.chains.conversation.memory import ConversationBufferWindowMemory

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")
# os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

def initialize_model():
    llm = ChatOpenAI(temperature=0, model_name="gpt-4o")
    # llm = ChatGroq(temperature=0, model_name="llama3-groq-70b-8192-tool-use-preview")
    #llm = ChatGroq(temperature=0, model_name="llama3-8b-8192")
    memory = ConversationBufferWindowMemory(memory_key="chat_history",return_messages=True,k=3, output_key="output")
    # search = TavilySearchResults(search_depth="advanced", max_results=5, include_domains=["https://www.booking.com/", "https://www.expedia.com/"])
    search = TavilySearchResults(search_depth="advanced", max_results=5)
    tools = [search]
    return llm, memory, tools
