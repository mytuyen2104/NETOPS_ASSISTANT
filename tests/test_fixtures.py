import unittest
from fastapi.testclient import TestClient
from shared.fixtures import call_tool,HOST
from services.frontend.main import app as frontend
from services.agent.main import app as agent
from services.llm_gateway.main import app as gateway
from services.mcp_tools.main import app as tools

class StandaloneTests(unittest.TestCase):
    def test_frontend_mock(self):
        with TestClient(frontend) as c:
            r=c.post('/api/v1/chat',json={'question':'DNS'})
            self.assertEqual(r.status_code,200)
            self.assertIn('event: tool_result',r.text)
            self.assertIn('event: done',r.text)
    def test_agent_mock(self):
        with TestClient(agent) as c:
            r=c.post('/api/v1/chat',json={'question':'DNS'})
            self.assertIn('"name":"dns_lookup"',r.text)
            self.assertIn('"simulated":true',r.text)
    def test_gateway_mock(self):
        with TestClient(gateway) as c:
            r=c.post('/v1/plan',json={'question':'DNS','allowed_tools':['dns_lookup']})
            self.assertEqual(r.json()['calls'],[{'name':'dns_lookup','arguments':{'host':HOST}}])
            r=c.post('/v1/answer',json={'question':'DNS','results':[]})
            self.assertIn('event: delta',r.text)
    def test_tools_mock(self):
        with TestClient(tools) as c:
            r=c.post('/mock/rpc',json={'jsonrpc':'2.0','id':1,'method':'tools/list'})
            self.assertEqual(len(r.json()['result']['tools']),4)
    def test_scope(self):
        self.assertTrue(call_tool('ping_host',{'host':HOST}).ok)
        self.assertFalse(call_tool('ping_host',{'host':'outside.invalid'}).ok)
        self.assertFalse(call_tool('check_port',{'host':HOST,'port':444}).ok)
        self.assertFalse(call_tool('read_log',{'log_id':'../secret'}).ok)
if __name__=='__main__':unittest.main()
