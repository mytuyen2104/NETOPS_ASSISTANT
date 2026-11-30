"""Group 4 starter. Local mock or real HTTP connections to the mock services."""
import os, uuid, json
import httpx
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from shared.contracts import ChatRequest, PlanRequest, PlanResponse, AnswerRequest, ToolResult, sse, SSE_HEADERS, VERSION
from shared.fixtures import TOOLS
from shared.mock_stream import local_events
from shared.config import read_mode

app = FastAPI(title="NetOps Agent starter",version=VERSION)
MODE=read_mode("AGENT_MODE")
LLM_URL=os.getenv("LLM_BASE_URL","http://127.0.0.1:8001").rstrip("/")
TOOLS_URL=os.getenv("TOOLS_BASE_URL","http://127.0.0.1:8002").rstrip("/")
ALLOWED=[t["name"] for t in TOOLS]

@app.get("/health")
def health():
    return {"status":"ok","service":"agent","mode":MODE,"contract_version":VERSION}

async def integrated_events(req: ChatRequest, request: Request):
    rid=str(uuid.uuid4())
    yield sse("meta",{"request_id":rid,"simulated":True,"contract_version":VERSION})
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(15.0,connect=3.0)) as client:
            response=await client.post(LLM_URL+"/v1/plan",json=PlanRequest(question=req.question,allowed_tools=ALLOWED).model_dump())
            response.raise_for_status()
            p=PlanResponse.model_validate(response.json())
            results=[]
            for i,c in enumerate(p.calls):
                if await request.is_disconnected(): return
                if c.name not in ALLOWED: raise ValueError("tool not allowed")
                cid=f"call-{i+1}"
                yield sse("tool_start",{"call_id":cid,**c.model_dump()})
                response=await client.post(TOOLS_URL+"/mock/rpc",json={"jsonrpc":"2.0","id":cid,"method":"tools/call","params":c.model_dump()})
                response.raise_for_status(); body=response.json()
                if body.get("id")!=cid or "error" in body: raise ValueError("invalid tool response")
                r=ToolResult.model_validate(body["result"]["structuredContent"])
                if r.name!=c.name: raise ValueError("mismatched tool")
                results.append(r)
                yield sse("tool_result",{"call_id":cid,**r.model_dump()})
            async with client.stream("POST",LLM_URL+"/v1/answer",json=AnswerRequest(question=req.question,results=results).model_dump()) as response:
                response.raise_for_status()
                event=""; data=[]; finished=False
                async for line in response.aiter_lines():
                    if await request.is_disconnected(): return
                    if line.startswith("event:"): event=line[6:].strip()
                    elif line.startswith("data:"): data.append(line[5:].lstrip())
                    elif not line:
                        if event and data:
                            payload=json.loads("\n".join(data))
                            if event=="done":
                                if payload.get("status")!="ok": raise ValueError("gateway failure")
                                finished=True
                                break
                            if event=="error": raise ValueError("gateway error")
                            if event in ("delta","usage"): yield sse(event,payload)
                        event=""; data=[]
                if not finished: raise ValueError("incomplete stream")
            yield sse("done",{"status":"ok"})
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        yield sse("error",{"code":"UPSTREAM_ERROR","message":"Dịch vụ phụ trợ không khả dụng hoặc phản hồi không hợp lệ."})
        yield sse("done",{"status":"error"})

@app.post("/api/v1/chat")
async def chat(req: ChatRequest,request: Request):
    generator=integrated_events(req,request) if MODE=="connected" else local_events(req)
    return StreamingResponse(generator,media_type="text/event-stream",headers=SSE_HEADERS)
