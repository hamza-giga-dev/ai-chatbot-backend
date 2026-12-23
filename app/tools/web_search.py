
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

search_client = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
)


@tool
def web_search(query: str) -> str:
    """Search the internet for current information and recent developments."""

    print(f"\n WEB SEARCH TOOL EXECUTED: {query}")

    results = search_client.invoke({
        "query": query
    })

    print("WEB SEARCH COMPLETED!")

    return str(results)
