from pydantic_ai import RunContext
import httpx
from datetime import datetime
from ddgs import DDGS

# --- Simple Web Search (Wikipedia only) ---
async def web_search(ctx: RunContext[str], query: str) -> str:
    try:
        async with httpx.AsyncClient() as client:
            res = await client.get(
                "https://en.wikipedia.org/w/api.php",
                params={
                    "action": "opensearch",
                    "search": query,
                    "limit": 3,
                    "format": "json"
                },
                timeout=10
            )

            data = res.json()
            titles = data[1]
            desc = data[2]
            urls = data[3]

            if not titles:
                return "No results found."

            out = "Wikipedia:\n"
            for i in range(len(titles)):
                out += f"- {titles[i]}\n"
                if desc[i]:
                    out += f"  {desc[i]}\n"
                if urls[i]:
                    out += f"  {urls[i]}\n"
            return out

    except Exception as e:
        return f"Error: {e}"


# --- Simple DuckDuckGo Search ---
async def duck_search(ctx: RunContext[str], query: str) -> str:
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))

        if not results:
            return "No DuckDuckGo results."

        out = "DuckDuckGo:\n"
        for r in results:
            out += f"- {r.get('title')}\n"
            out += f"  {r.get('body')}\n"
            out += f"  {r.get('url')}\n"
        return out

    except Exception as e:
        return f"DuckDuckGo Error: {e}"


# --- Simple Date & Time Tool ---
async def get_date_time(ctx: RunContext[str]) -> str:
    return datetime.now().strftime("Current Time: %A, %B %d, %Y %I:%M:%S %p")
