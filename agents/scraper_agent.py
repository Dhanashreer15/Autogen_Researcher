from autogen_agentchat.agents import AssistantAgent
from autogen_core.tools import FunctionTool
from tools.scraper_tool import fetch_and_parse_tool

class ScraperAgent(AssistantAgent):
    def __init__(self, name, model_client):
        self.scrape_tool = FunctionTool(
            func=fetch_and_parse_tool,
            name="fetch_and_parse",
            description="Fetch and parse webpage content from URL"
        )
        super().__init__(
            name=name,
            model_client=model_client,
            description="Scrapes webpage content for a given URL",
            tools=[self.scrape_tool]
        )

    async def run(self, url: str):
        result = await fetch_and_parse_tool(url)
        # result = await self.run_tool("fetch_and_parse", {"url": url})
        return result
