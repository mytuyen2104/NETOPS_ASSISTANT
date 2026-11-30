"""Group 3 starter. JSON-RPC fixture endpoint, NOT a standards-compliant MCP server.
Replace/add a genuine MCP SDK Streamable HTTP endpoint; stdio is optional.
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from shared.fixtures import TOOLS, call_tool
from shared.contracts import VERSION
import json

app = FastAPI(title="NetOps Tools (JSON-RPC mock only)", version=VERSION)

@app.get("/health")
def health():
    return {"status":"ok","service":"mcp_tools","mode":"mock-jsonrpc","contract_version":VERSION}

@app.post("/mock/rpc")
async def rpc(request: Request):
    def err(id_,code,message):
        return {"jsonrpc":"2.0","id":id_,"error":{"code":code,"message":message}}
    try:
        body = await request.json()
    except ValueError:
        return err(None,-32700,"Parse error")
    if not isinstance(body,dict):
        return err(None,-32600,"Invalid Request")
    id_ = body.get("id")
    if body.get("jsonrpc") != "2.0" or not isinstance(id_,(str,int)) or isinstance(id_,bool):
        return err(None,-32600,"Invalid Request")
    method,params=body.get("method"),body.get("params",{})
    if not isinstance(params,dict):
        return err(id_,-32602,"Invalid params")
    if method == "tools/list":
        result={"tools":TOOLS}
    elif method == "tools/call":
        name,args=params.get("name"),params.get("arguments",{})
        if not isinstance(name,str) or not isinstance(args,dict):
            return err(id_,-32602,"Invalid params")
        r=call_tool(name,args).model_dump()
        result={"content":[{"type":"text","text":json.dumps(r,ensure_ascii=False)}],"structuredContent":r,"isError":not r["ok"]}
    else:
        return err(id_,-32601,"Method not found (mock only)")
    return {"jsonrpc":"2.0","id":id_,"result":result}
