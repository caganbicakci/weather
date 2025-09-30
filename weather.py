from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
import dotenv
import os

# Initialize FastMCP server
mcp = FastMCP("weather")

# Constants
WEATHER_API_BASE = "http://api.weatherapi.com/v1/"
USER_AGENT = "weather-app/1.0"

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

