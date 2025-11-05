# import json
# from autogen_agentchat.agents import AssistantAgent

# class ExtractorAgent(AssistantAgent):
#     def __init__(self, name, model_client):
#         super().__init__(
#             name=name,
#             model_client=model_client,
#             description="Extracts structured JSON based on user intent and subsections",
#             tools=[]
#         )

#     async def run(self, content: str, intent: str, subsections_spec: dict):
#         prompt = (
#             f"You are an extractor. Use only the provided content (no external knowledge).\n"
#             f"User intent: {intent}\n"
#             f"Subsection Spec: {json.dumps(subsections_spec, indent=2)}\n"
#             f"Content:\n{content}\n\n"
#             f"Output valid JSON matching the spec."
#         )
#         resp = await self.model_client.acomplete(prompt=prompt, max_tokens=1200)
#         # resp.choices[0].message["content"] typically; adapt based on AutoGen version
#         raw = resp.choices[0].message["content"]
#         # Attempt JSON parse, but if fails, return raw
#         try:
#             parsed = json.loads(raw)
#         except Exception:
#             parsed = raw
#         return {
#             "intent": intent,
#             "extraction": parsed
#         }


import json
from autogen_agentchat.agents import AssistantAgent
from autogen_core.models import UserMessage

class ExtractorAgent(AssistantAgent):
    def __init__(self, name, model_client):
        self.model_client = model_client  # ✅ Fix for attribute error
        super().__init__(
            name=name,
            model_client=model_client,
            description="Extracts structured JSON based on user intent and subsections",
            tools=[]
        )
    
    async def run(self, content: str, intent: str, subsections_spec: dict):
        prompt = (
            f"You are an extractor. Use only the provided content (no external knowledge).\n"
            f"User intent: {intent}\n"
            f"Subsection Spec: {json.dumps(subsections_spec, indent=2)}\n"
            f"Content:\n{content}\n\n"
            f"Output valid JSON matching the spec."
        )
        # print("🔍 Available methods:", dir(self.model_client))
        
        response = await self.model_client.create([UserMessage(content=prompt, source="user")])
        raw = response.choices[0].message.get("content", "")

        # resp = await self.model_client.create(messages=[{"role": "user", "content": prompt}])
         # resp.choices[0].message["content"] typically; adapt based on AutoGen version
        # resp = await self.model_client.acomplete(prompt=prompt, max_tokens=1200)  # ✅ Correct
        raw = resp.choices[0].message.get("content", "")

        # raw = resp.get("content", "")
        # Attempt JSON parse, but if fails, return raw
        print("🔍 Raw LLM output:\n", raw)

        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = raw

        return {
            "intent": intent,
            "extraction": parsed
        }


