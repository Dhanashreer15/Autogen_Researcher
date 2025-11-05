import asyncio
import json
from config import GEMINI_MODEL, GEMINI_API_KEY
from autogen_ext.models.openai._model_info import ModelInfo
from autogen_ext.models.openai import OpenAIChatCompletionClient
from agents.url_fetcher_agent import URLFetcherAgent
from agents.scraper_agent import ScraperAgent
from agents.extractor_agent import ExtractorAgent
from agents.report_generator_agent import ReportGeneratorAgent

# -----------------------------
# Gemini model configuration
# -----------------------------
gemini_model_info = ModelInfo(
    model="gemini-1.5",
    max_tokens=4096,
    temperature=0.5,
    vision=False,
    function_calling=True,
    json_output=True,
    family="gemini",
    structured_output=True
)

# -----------------------------
# Initialize Gemini LLM client
# -----------------------------
gemini_llm = OpenAIChatCompletionClient(
    model=GEMINI_MODEL,
    api_key=GEMINI_API_KEY,
    model_info=gemini_model_info
)

# -----------------------------
# Initialize agents
# -----------------------------
url_agent = URLFetcherAgent("url_fetcher", model_client=gemini_llm)
scraper_agent = ScraperAgent("scraper", model_client=gemini_llm)
extractor_agent = ExtractorAgent("extractor", model_client=gemini_llm)
reporter_agent = ReportGeneratorAgent("reporter", model_client=gemini_llm)

# -----------------------------
# Main flow function
# -----------------------------
async def main_flow_function(company: str, product: str, intent: str, subsections_spec: dict):
    try:
        # Step 1: Search URLs
        search_output = await url_agent.run(company, product, intent, subsections_spec)
        print("🔍 Search output:\n", json.dumps(search_output, indent=2))

        if not search_output.get("urls"):
            print("⚠️ No URLs found. Exiting.")
            return {"error": "No URLs found"}

        # Step 2: Scrape first URL
        first_url = search_output["urls"][0]["url"]
        scrape_output = await scraper_agent.run(first_url)
        print("🧹 Scrape output:\n", json.dumps(scrape_output, indent=2)[:500])

        # Step 3: Extract structured JSON
        extract_output = await extractor_agent.run(scrape_output["content"], intent, subsections_spec)
        print("📦 Extract output:\n", json.dumps(extract_output, indent=2)[:500])

        # Step 4: Generate report
        report_output = await reporter_agent.run(extract_output)
        print("📝 Report output:\n", json.dumps(report_output, indent=2))

        return report_output

    except Exception as e:
        print(f"❌ Error in main flow: {str(e)}")
        return {"error": str(e)}
    finally:
        await gemini_llm.close()

# -----------------------------
# Local test run
# -----------------------------
if __name__ == "__main__":
    example_company = "ExampleCorp"
    example_product = "ExProduct"
    example_intent = "technical summary"
    example_subsections_spec = {
        "capabilities_limits": {
            "group": "capabilities_limits",
            "relevant": True,
            "topic": "Product Capabilities & Limitations",
            "capabilities": [],
            "limits": [],
            "notes": ""
        },
        "provenance": {
            "group": "provenance",
            "relevant": True,
            "topic": "Source Provenance",
            "source": {
                "source_id": "",
                "title": "",
                "url": "",
                "publisher": "",
                "published_date": "",
                "accessed_date": "",
                "doc_type": ""
            },
            "untime_summary": {
                "detected_language": "",
                "word_count": 0
            },
            "note": ""
        }
    }

    asyncio.run(main_flow_function(
        example_company,
        example_product,
        example_intent,
        example_subsections_spec
    ))
