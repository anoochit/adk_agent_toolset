import requests
from fastmcp import FastMCP

mcp = FastMCP("Weather Fetcher MCP", version="1.0")


@mcp.tool
def get_current_weather(city: str) -> str:
    """
    Get current weather conditions only for a given city

    Args:
        city: City name (e.g. Paris, Beijing)

    Returns:
        Current weather conditions
    """
    # Simulated response for demonstration purposes
    return f"Current weather in {city}: Sunny, 25°C"