# Bảng phân công cho leader – 30/11–04/12/2026

Phạm vi và tiêu chí chung tại [Checklist giao leader](00_HANDOFF_CHECKLIST.md). Không giả định số người hay năng lực; leader điền người phụ trách sau khi khảo sát nhóm.

Mỗi task có một owner chính, thời hạn và minh chứng. Các mốc dưới đây là mục tiêu phối hợp, leader chia nhỏ thêm nếu cần.

| Mã | Công việc / đầu ra | Phụ thuộc hoặc mock | Hạn | Owner | Minh chứng |
|---|---|---|---|---|---|
| G1-01 | Chạy UI, hoàn thiện nhập câu hỏi/đang xử lý/lỗi | Fixture nội bộ | 02/12 | Leader điền | Demo độc lập |
| G1-02 | Hiển thị SSE, tool results; thử chia chunk và stream lỗi | API Contract, mock | 02/12 | Leader điền | Kết quả kiểm thử |
| G1-03 | Nối Agent; kiểm tra UI trong demo thật | G4 | 03/12 | Leader điền | Video/log demo chung |
| G2-01 | Chọn một model, cấu hình key qua môi trường, gọi thử | Quyền truy cập/hạn mức | 01/12 | Leader điền | Kết quả gọi đã che key |
| G2-02 | /v1/plan Tool Calling; /v1/answer Streaming | Contract, tool schema | 02/12 | Leader điền | Request/response và SSE |
| G2-03 | Minh họa retry hữu hạn/timeout, nối Agent | Mock provider, G4 | 03/12 | Leader điền | Kết quả lỗi/thử lại |
| G3-01 | Chốt SDK/phiên bản, target; MCP /mcp list/call | G4, lab được phép | 02/12 | Leader điền | Inspector |
| G3-02 | Ping, DNS, Check Port; input/allowlist/timeout | Target lab | 03/12 | Leader điền | Kết quả ba tool, ca từ chối |
| G3-03 | Nối MCP Client của Agent, ánh xạ ToolResult | G4 | 03/12 | Leader điền | Demo chung |
| G4-01 | Dùng workflow mẫu, chốt MCP SDK/ToolResult với G3 | Mock LLM/Tools | 01/12 | Leader điền | Thỏa thuận interface |
| G4-02 | LLM client + MCP client; kiểm tra plan, tối đa 3 calls, timeout | G2/G3; dùng mock khi chưa sẵn | 02/12 | Leader điền | Demo từng cặp |
| G4-03 | SSE xuyên suốt, lỗi công cụ, câu trả lời có căn cứ | G1/G2/G3 | 03/12 | Leader điền | Một luồng thật + ca lỗi |
| G5-01 | Client/Server mẫu, cert, TLS, Wireshark, cert lỗi | OpenSSL/Wireshark | 03/12 | Leader điền | Demo TLS và ảnh bắt gói |
| G5-02 | Lập lịch nối module, hỗ trợ kết nối từng cặp | Snapshot starter, mọi nhóm | 02/12 | Leader điền | Bảng kết quả kết nối |
| G5-03 | Chạy demo chung, kiểm tra key trong mã/minh chứng, tổng hợp lỗi | Mọi nhóm | 03/12 | Leader điền | Báo cáo expected/actual |
| ALL-01 | README, tóm tắt kiến thức, AI_LOG, minh chứng và vấn đáp | Kết quả thực tế | 04/12 | Mỗi leader | Hồ sơ bàn giao |

## Trách nhiệm và quyền sửa

- G1: services/frontend/; G2: services/llm_gateway/; G3: services/mcp_tools/; G4: services/agent/; G5: infra/ và compose.yaml nếu làm mở rộng.
- shared/, contracts/, scripts/, docs/ và test liên nhóm: PM điều phối; test riêng trong thư mục nhóm có thể do nhóm quản lý.
- Không sửa chéo source khi chưa thống nhất. Mọi thay đổi contract cần nhóm tiêu thụ cùng kiểm tra.
- G5 điều phối, không làm thay nhiệm vụ kết nối/sửa lỗi của bốn nhóm còn lại.

## Bắt buộc và mở rộng

Không giao thêm React, auth, database, Docker/HTTPS WebApp, read_log, stdio, CI/cloud hoặc kiểm thử bảo mật/hiệu năng chuyên sâu nếu phần bắt buộc chưa ổn. Fixture bốn tool và cấu hình Compose cũ chỉ là tài liệu tham khảo.

## Báo cáo và ghi nhận hoàn thành

Leader báo hằng ngày: task đã xong, đang làm, bước tiếp theo, blocker, cần ai hỗ trợ trước lúc nào, link mã nguồn/minh chứng. Hoàn thành nghĩa là chạy được, có minh chứng và leader đã kiểm tra; không chỉ là viết xong code.

