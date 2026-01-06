from langchain_tavily import TavilySearch

from crewai.tools import tool

@tool("tavily_web_search_tool")
def tavily_web_search_tool(query: str) -> str:
    """
    Perform a real-time web search to retrieve up-to-date information from the internet.
    Expects 'query' key in kwargs.
    """
    if not query:
        return "[]"

    tavily = TavilySearch(max_results=10)
    return tavily.invoke({
        "query": query,
        "search_depth": "advanced"
    })
