import logging
from autogen_agentchat.agents import AssistantAgent
from autogen_core.tools import FunctionTool
from tools.search_tool import search_urls_tool

logger = logging.getLogger(__name__)

class URLFetcherAgent(AssistantAgent):
    def __init__(self, name, model_client):
        # Define search tool
        search_tool = FunctionTool(
            func=search_urls_tool,
            name="search_urls",
            description="Search for URLs relevant to company/product/intent"
        )

        # Initialize the assistant agent
        super().__init__(
            name=name,
            model_client=model_client,
            description="Searches for relevant URLs based on company, product, and intent",
            tools=[search_tool]
        )

    async def run(self, company: str, product: str, intent: str, subsections: dict):
        print("\n[URL Fetcher Agent] Starting research process")
        print(f"[URL Fetcher Agent] Parameters:")
        print(f"- Company: {company}")
        print(f"- Product: {product}")
        print(f"- Intent: {intent}")
        print(f"- Subsections: {list(subsections.keys())}")
        
        # Construct search query
        query = f"{company} {product} {intent} {' '.join(subsections.keys())}"
        print(f"[URL Fetcher Agent] Constructed query: {query}")

        try:
            tools_list = getattr(self, "_tools", None) or getattr(self, "tools", None)
            if not tools_list:
                logger.error("No tools found in URLFetcherAgent")
                raise ValueError("No tools found in URLFetcherAgent")

            search_tool = None
            for t in tools_list:
                if getattr(t, "name", None) == "search_urls":
                    search_tool = t
                    break

            if not search_tool:
                logger.error("Search tool not found in tools list")
                raise ValueError("Tool 'search_urls' not found in URLFetcherAgent")

            # Execute the search with the constructed query
            logger.info("Executing search query...")
            result = await search_urls_tool(inputs={"query": query})
            
            if "error" in result:
                logger.error(f"Search error: {result['error']}")
                if 'details' in result:
                    logger.error(f"Error details: {result['details']}")
                    
            urls = result.get("urls", [])



            if not urls:
                logger.warning(f"No URLs found for query: {query}")
            else:
                logger.info(f"Found {len(urls)} URLs")
                for url in urls:
                    logger.info(f"URL: {url['url']}, Score: {url['relevance_score']}")

            return {
                "query": query,
                "urls": urls
            }
        except Exception as e:
            logger.error(f"Error in URLFetcherAgent: {str(e)}")
            raise
