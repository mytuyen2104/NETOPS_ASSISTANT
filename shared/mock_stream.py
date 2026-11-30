"""Frozen reference mock for independent development of UI and Agent."""
import uuid
from shared.contracts import ChatRequest, PlanRequest, AnswerRequest, sse, VERSION
from shared.fixtures import TOOLS, plan, call_tool, answer
ALLOWED=[t["name"] for t in TOOLS]

async def local_events(req: ChatRequest):
    rid=str(uuid.uuid4())
    yield sse("meta",{"request_id":rid,"simulated":True,"contract_version":VERSION})
    results=[]
    for i,c in enumerate(plan(PlanRequest(question=req.question,allowed_tools=ALLOWED)).calls):
        cid=f"call-{i+1}"
        yield sse("tool_start",{"call_id":cid,**c.model_dump()})
        r=call_tool(c.name,c.arguments);results.append(r)
        yield sse("tool_result",{"call_id":cid,**r.model_dump()})
    for i,word in enumerate(answer(AnswerRequest(question=req.question,results=results)).split(" ")):
        yield sse("delta",{"text":(" " if i else "")+word})
    yield sse("usage",{"input_tokens":None,"output_tokens":None,"cost_usd":None,"simulated":True})
    yield sse("done",{"status":"ok"})

