import asyncio
import json
from movie_client import MovieApiClient


async def main():
    client = MovieApiClient()
    print("--- Исследование API (поиск 'Матрица') ---")

    result = await client.search_movie("Матрица", limit=5)

    if "error" in result:
        print(f"❌ Ошибка {result.get('status', '')}: {result['error']}")
        print(f"Детали: {result.get('detail')}")
    else:
        print("✅ Данные получены!")
        print(json.dumps(result, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
