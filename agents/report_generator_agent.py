import json
from autogen_agentchat.agents import AssistantAgent

class ReportGeneratorAgent(AssistantAgent):
    def __init__(self, name, model_client):
        super().__init__(
            name=name,
            model_client=model_client,
            description="Generates a summary report from extracted JSON (no new facts).",
            tools=[]
        )

    async def run(self, extracted_json: dict):
        prompt = (
            f"You are a summarizer. Use only the following JSON (do not invent new facts):\n"
            f"{json.dumps(extracted_json, indent=2)}\n\n"
            "Return JSON with fields:\n"
            "{ \"summary\": \"...\", \"key_points\": [\"...\"] }"
        )
        resp = await self.model_client.acomplete(prompt=prompt, max_tokens=800)
        raw = resp.choices[0].message["content"]
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = raw
        return parsed
