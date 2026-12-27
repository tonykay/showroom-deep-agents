from langchain_core.tools import tool

@tool
def web_search(query: str, max_results: int = 5) -> str:
    """Search the web for information on a topic."""
    return f"[Simulated search results for: {query}]\n- Result 1: {query} overview\n- Result 2: {query} best practices\n- Result 3: {query} common patterns"
