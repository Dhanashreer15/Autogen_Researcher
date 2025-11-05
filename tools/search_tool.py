import aiohttp
import logging
from typing import Dict
from config import SERPER_API_KEY, SERPER_SEARCH_URL

# Set up logging
logging.basicConfig(level=logging.INFO,
                   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def search_urls_tool(inputs: dict) -> Dict:
    query = inputs["query"]
    logger.info(f"Starting search with query: {query}")
    logger.info(f"Using Serper API key: {SERPER_API_KEY[:4]}..." if SERPER_API_KEY else "No API key found!")

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "q": query,
        "num": 10,
        "autocorrect": True,
        "type": "search"
    }

    try:
        print(f"\n[Search Tool] Making search request:")
        print(f"- Query: {query}")
        print(f"- API Key present: {'Yes' if SERPER_API_KEY else 'No'}")

        if not SERPER_API_KEY:
            print("[Search Tool] ERROR: No SERPER_API_KEY found in environment!")
            return {"error": "No SERPER_API_KEY configured", "urls": []}

        async with aiohttp.ClientSession() as session:
            print(f"[Search Tool] Sending request to Serper API...")
            async with session.post(SERPER_SEARCH_URL, headers=headers, json=payload) as resp:
                if resp.status != 200:
                    error_text = await resp.text()
                    print(f"[Search Tool] ERROR: API request failed with status {resp.status}")
                    print(f"[Search Tool] Error details: {error_text}")
                    return {"error": f"Serper request failed: {resp.status}", "details": error_text}
                data = await resp.json()
                result_count = len(data.get('organic', []))
                print(f"[Search Tool] Received {result_count} results from API")

        results = []
        organic_results = data.get("organic", [])
        for i, item in enumerate(organic_results):
            results.append({
                "url": item.get("link"),
                "title": item.get("title"),
                "description": item.get("snippet", ""),
                "relevance_score": round(1.0 - (i * 0.05), 2)
            })

        logger.info(f"Returning {len(results)} processed URLs")
        return {"urls": results}

    except Exception as e:
        logger.error(f"Error during search: {str(e)}")
        return {"error": f"Search failed: {str(e)}", "urls": []}
