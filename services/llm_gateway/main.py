"""Group 2 starter: replace deterministic fixtures with real provider adapter."""
import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from shared.contracts import PlanRequest, PlanResponse, AnswerRequest, sse, SSE_HEADERS, VERSION
from shared.fixtures import plan, answer

app = FastAPI(title="NetOps LLM Gateway (mock)", version=VERSION)

@app.get("/health")
def health():
    return {"status":"ok","service":"llm_gateway","mode":"mock","contract_version":VERSION}

@app.post("/v1/plan", response_model=PlanResponse)
def generate_plan(req: PlanRequest):
    return plan(req)

@app.post("/v1/answer")
async def generate_answer(req: AnswerRequest):
    async def events():
        for i, word in enumerate(answer(req).split(" ")):
            yield sse("delta", {"text": (" " if i else "") + word})
            await asyncio.sleep(0.003)
        yield sse("usage", {"input_tokens":None,"output_tokens":None,"cost_usd":None,"simulated":True})
        yield sse("done", {"status":"ok"})
    return StreamingResponse(events(), media_type="text/event-stream", headers=SSE_HEADERS)
