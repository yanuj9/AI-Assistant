import requests
from fastmcp import FastMCP

mcp = FastMCP("Weather Server")

@mcp.tool()
def get_city_weather(city):
    """Returns the live weather of a given city"""
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url=url, timeout=10)
    response.raise_for_status() # raises HTTPerror if something went wrong
    return response.text

mcp.run(show_banner=False)