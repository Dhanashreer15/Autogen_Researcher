from fastapi import FastAPI
from pydantic import BaseModel
from main import main_flow_function

app = FastAPI()

class RequestBody(BaseModel):
    company: str
    product: str
    intent: str
    subsections_spec: dict

@app.post("/run_research")
async def run_research(req: RequestBody):
    result = await main_flow_function(
        req.company, req.product, req.intent, req.subsections_spec
    )
    return result
