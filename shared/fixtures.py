"""Only synthetic fixtures. Never accesses real devices or calls an LLM."""
from shared.contracts import ToolCall, ToolResult, PlanRequest, PlanResponse, AnswerRequest

HOST = "lms.demo.local"
TOOLS = [
    {"name":"ping_host","description":"Simulated ping of demo host","inputSchema":{"type":"object","properties":{"host":{"type":"string","enum":[HOST]}},"required":["host"],"additionalProperties":False}},
    {"name":"dns_lookup","description":"Simulated DNS lookup","inputSchema":{"type":"object","properties":{"host":{"type":"string","enum":[HOST]}},"required":["host"],"additionalProperties":False}},
    {"name":"check_port","description":"Simulated TCP port check","inputSchema":{"type":"object","properties":{"host":{"type":"string","enum":[HOST]},"port":{"type":"integer","enum":[443]}},"required":["host","port"],"additionalProperties":False}},
    {"name":"read_log","description":"Read fixed synthetic log","inputSchema":{"type":"object","properties":{"log_id":{"type":"string","enum":["sample"]}},"required":["log_id"],"additionalProperties":False}},
]


def plan(req: PlanRequest) -> PlanResponse:
    q = req.question.lower()
    # Deterministic routing for the starter, not AI. Targets are intentionally fixed.
    if "log" in q or "nhật ký" in q:
        calls = [ToolCall(name="read_log", arguments={"log_id":"sample"})]
    elif "dns" in q or "tên miền" in q:
        calls = [ToolCall(name="dns_lookup", arguments={"host":HOST})]
    elif "port" in q or "cổng" in q:
        calls = [ToolCall(name="check_port", arguments={"host":HOST,"port":443})]
    else:
        calls = [ToolCall(name="ping_host", arguments={"host":HOST}), ToolCall(name="dns_lookup", arguments={"host":HOST}), ToolCall(name="check_port", arguments={"host":HOST,"port":443})]
    return PlanResponse(calls=[c for c in calls if c.name in req.allowed_tools])


def call_tool(name: str, args: dict) -> ToolResult:
    expected = {"ping_host":{"host":HOST},"dns_lookup":{"host":HOST},"check_port":{"host":HOST,"port":443},"read_log":{"log_id":"sample"}}
    if name not in expected or args != expected[name] or (name == "check_port" and type(args.get("port")) is not int):
        return ToolResult(name=name, ok=False, simulated=True, error="OUT_OF_SCOPE")
    fixtures = {
        "ping_host":{"host":HOST,"reachable":True,"rtt_ms":12},
        "dns_lookup":{"host":HOST,"addresses":["192.0.2.10"]},
        "check_port":{"host":HOST,"port":443,"open":False},
        "read_log":{"log_id":"sample","lines":["[DEMO] TLS handshake failed","[DEMO] service unavailable"]},
    }
    return ToolResult(name=name, ok=True, simulated=True, data=fixtures[name])


def answer(req: AnswerRequest) -> str:
    chunks = ["[MÔ PHỎNG] Đây là kết quả kiểm tra trên dữ liệu giả lập, không phải sự cố mạng thật."]
    for r in req.results:
        if not r.ok:
            chunks.append(f"{r.name}: kiểm tra không thành công ({r.error}).")
        elif r.name == "ping_host":
            chunks.append("Máy chủ mẫu phản hồi ping.")
        elif r.name == "dns_lookup":
            chunks.append("DNS mẫu phân giải thành địa chỉ tài liệu 192.0.2.10.")
        elif r.name == "check_port":
            chunks.append("Cổng 443 của dịch vụ mẫu không mở; cần xác minh dịch vụ HTTPS và chính sách truy cập.")
        elif r.name == "read_log":
            chunks.append("Nhật ký mẫu ghi nhận lỗi bắt tay TLS và dịch vụ không sẵn sàng.")
    if not req.results:
        chunks.append("Không có kết quả công cụ để chẩn đoán.")
    chunks.append("Không thay đổi cấu hình mạng. Kỹ thuật viên cần kiểm chứng trước khi xử lý.")
    return " ".join(chunks)
