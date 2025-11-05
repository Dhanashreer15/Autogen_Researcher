import aiohttp
from bs4 import BeautifulSoup
from typing import Dict
from config import MAX_TEXT_CHARS

async def fetch_and_parse_tool(url: str) -> Dict:
    """
    Fetches URL HTML and extracts plain text content.
    Returns: { "url": "...", "content": "...", "word_count": X }
    """
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            content_type = resp.headers.get("Content-Type", "")
            if "text/html" not in content_type:
                return {
                    "url": url,
                    "content": "",
                    "word_count": 0,
                    "error": f"Skipped non-HTML content: {content_type}"
                }
            html = await resp.text()
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator="\n")
    cleaned = " ".join(text.split())
    if len(cleaned) > MAX_TEXT_CHARS:
        cleaned = cleaned[:MAX_TEXT_CHARS]
    word_count = len(cleaned.split())
    return {"url": url, "content": cleaned, "word_count": word_count}




    
