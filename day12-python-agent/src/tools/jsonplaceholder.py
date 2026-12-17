import json
from urllib.request import urlopen

from config.settings import API_BASE_URL


def fetch_posts(limit: int = 3) -> list:
    url = f"{API_BASE_URL}/posts"

    with urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data[:limit]
