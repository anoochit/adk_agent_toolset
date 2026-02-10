import requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="Weather API",
    description="API for retrieving weather information",
    version="1.0.0",
    servers=[{"url": "http://localhost:8200", "description": "Local server"}],
)

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/weather/{city}", tags=["Weather"])
async def get_current_weather(city: str):
    """
    Get current weather conditions only for a given city

    Args:
        city: City name (e.g., Paris, Beijing)

    Returns:
        Current weather conditions
    """
    try:
        city_formatted = city.replace(" ", "+")
        url = f"https://wttr.in/{city_formatted}?format=3"

        headers = {"User-Agent": "curl/7.68.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        weather = response.text.strip()

        if "Unknown location" in weather:
            return f"Location '{city}' not found."

        return f"Current weather in {city.title()}: {weather}"

    except Exception as e:
        return f"Error: {str(e)}"


@app.get("/health", tags=["Health"])
def health_check() -> dict:
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8200)
