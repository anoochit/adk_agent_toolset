import requests
from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import (
    OpenAPIToolset,
)


# --- Tool Definition ---
def get_current_weather(city: str) -> str:
    """
    Get current weather conditions only for a given city

    Args:
        city: City name (e.g., Paris, Beijing)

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


# --- MCP Toolset Definition ---
mcp_toolset = McpToolset(
    connection_params=StreamableHTTPConnectionParams(url="http://127.0.0.1:8100/mcp"),
)


# --- OpenAPI Toolset Definition ---
openapi_spec_json = """{"openapi":"3.1.0","info":{"title":"Weather API","description":"API for retrieving weather information","version":"1.0.0"},"servers":[{"url":"http://localhost:8200","description":"Local server"}],"paths":{"/weather/{city}":{"get":{"tags":["Weather"],"summary":"Get Current Weather","description":"Get current weather conditions only for a given cityArgs:    city: City name (e.g., Paris, Beijing)Returns:    Current weather conditions","operationId":"get_current_weather_weather__city__get","parameters":[{"name":"city","in":"path","required":true,"schema":{"type":"string","title":"City"}}],"responses":{"200":{"description":"Successful Response","content":{"application/json":{"schema":{}}}},"422":{"description":"Validation Error","content":{"application/json":{"schema":{"$ref":"#/components/schemas/HTTPValidationError"}}}}}}},"/health":{"get":{"tags":["Health"],"summary":"Health Check","operationId":"health_check_health_get","responses":{"200":{"description":"Successful Response","content":{"application/json":{"schema":{"additionalProperties":true,"type":"object","title":"Response Health Check Health Get"}}}}}}}},"components":{"schemas":{"HTTPValidationError":{"properties":{"detail":{"items":{"$ref":"#/components/schemas/ValidationError"},"type":"array","title":"Detail"}},"type":"object","title":"HTTPValidationError"},"ValidationError":{"properties":{"loc":{"items":{"anyOf":[{"type":"string"},{"type":"integer"}]},"type":"array","title":"Location"},"msg":{"type":"string","title":"Message"},"type":{"type":"string","title":"Error Type"},"input":{"title":"Input"},"ctx":{"type":"object","title":"Context"}},"type":"object","required":["loc","msg","type"],"title":"ValidationError"}}}}"""
openapi_toolset = OpenAPIToolset(spec_str=openapi_spec_json, spec_str_type="json")

# --- Agent Definition ---
root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="A helpful assistant for user questions.",
    instruction="Answer user questions to the best of your knowledge",
    # tools=[get_current_weather]
    # tools=[mcp_toolset],
    tools=[openapi_toolset],
)
