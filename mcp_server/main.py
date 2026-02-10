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
    try:
        city_formatted = city.replace(" ", "+")
        url = f"https://wttr.in/{city_formatted}?format=3"  # One-line format

        headers = {"User-Agent": "curl/7.68.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        weather = response.text.strip()

        if "Unknown location" in weather:
            return f"Location '{city}' not found."

        return f"Current weather in {city.title()}: {weather}"

    except Exception as e:
        return f"Error: {str(e)}"
