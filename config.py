from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
load_dotenv()
import os

PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "llama-3.3-70b-versatile"
HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY')
DATABASE_URL="postgresql://postgres:password@localhost:5432/interview_db"


async def get_agent():
    llm = ChatGroq(model = LLM_MODEL)
    client = MultiServerMCPClient(
        {
            "interview_booking": {
                "transport": "http",
                "url": "http://localhost:8000/mcp",
            }
        }
    )

    tools = await client.get_tools()
    agent = llm.bind_tools(tools)
    return agent