import os
import aiohttp
from dotenv import load_dotenv

load_dotenv()


class MovieApiClient:
    def __init__(self):
        self._api_key = os.getenv("MOVIE_API_KEY")
        self._base_url = "https://api.poiskkino.dev/v1.4/movie/search"

        if not self._api_key:
            raise ValueError("MOVIE_API_KEY не найден в .env")

    async def search_movie(self, query: str, limit: int = 10) -> dict:
        headers = {
            "Accept": "application/json",
            "X-API-KEY": self._api_key
        }
        params = {
            "query": query,
            "limit": limit
        }

        async with aiohttp.ClientSession() as session:
            async with session.get(self._base_url, headers=headers, params=params) as response:
                content_type = response.headers.get("Content-Type", "")
                if "application/json" not in content_type:
                    text = await response.text()
                    return {
                        "error": "Non-JSON response",
                        "status": response.status,
                        "detail": text[:200]
                    }

                if response.status != 200:
                    return {"error": response.status, "detail": await response.json()}

                return await response.json()
