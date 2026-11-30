"""Start all reference services on loopback. Ctrl+C stops all child processes."""
import os,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SERVICES=[("services.llm_gateway.main:app",8001,{}),("services.mcp_tools.main:app",8002,{}),("services.agent.main:app",8000,{"AGENT_MODE":"connected","LLM_BASE_URL":"http://127.0.0.1:8001","TOOLS_BASE_URL":"http://127.0.0.1:8002"}),("services.frontend.main:app",3000,{"FRONTEND_MODE":"connected","AGENT_BASE_URL":"http://127.0.0.1:8000"})]
def start():
    procs=[]
    try:
        for app,port,extra in SERVICES:
            env={**os.environ,**extra}
            procs.append(subprocess.Popen([sys.executable,"-m","uvicorn",app,"--host","127.0.0.1","--port",str(port)],cwd=ROOT,env=env))
        return procs
    except BaseException:
        stop(procs);raise

def stop(procs):
    for p in procs:
        if p.poll() is None:p.terminate()
    for p in procs:
        try:p.wait(timeout=5)
        except subprocess.TimeoutExpired:p.kill();p.wait()

if __name__=="__main__":
    procs=start()
    try:
        print("Demo: http://127.0.0.1:3000 (mock data only)",flush=True)
        while all(p.poll() is None for p in procs):time.sleep(0.5)
        raise SystemExit("A service stopped. Check logs/port conflicts.")
    except KeyboardInterrupt:pass
    finally:stop(procs)
