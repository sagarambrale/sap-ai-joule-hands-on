import os

APP_NAME = "Day 12 Python Agent"

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://jsonplaceholder.typicode.com"
)

DEFAULT_POST_LIMIT = 3
