# CHECKLIST GIAO LEADER – NETOPS ASSISTANT

**Thời gian:** 30/11–04/12/2026. **Demo và báo cáo:** 04/12/2026.

**Mục tiêu:** nghiên cứu công nghệ, thực hành được, giải thích được và ghép thành một sản phẩm minh họa. Không yêu cầu sản phẩm thương mại.

Tài liệu này là phạm vi giao việc hiện hành, thay cho kế hoạch 10 ngày trước đó. Không tự bổ sung yêu cầu mở rộng vào điều kiện đạt. Nếu đề bài gốc có yêu cầu khác, PM xác nhận với giảng viên và thông báo lại cho tất cả leader.

## 1. Bảng phân công tổng thể

| Nhóm | Phạm vi | Công việc bắt buộc | Bàn giao / cách xác nhận đạt |
|---|---|---|---|
| 1 – Frontend | `services/frontend/` | Tận dụng HTML/CSS/JS; nhập câu hỏi; đọc SSE; hiển thị câu trả lời, kết quả công cụ, đang xử lý và lỗi; thử với mock rồi nối Agent | UI chạy độc lập bằng mock; hiển thị đúng dữ liệu và câu trả lời trong demo chung |
| 2 – LLM Gateway | `services/llm_gateway/` | Một mô hình được phép dùng; `/v1/plan`, `/v1/answer`; Tool Calling; Streaming; minh họa retry hữu hạn/timeout; API Key ở backend qua môi trường | Gọi LLM thật; trả plan đúng schema; stream câu trả lời dựa trên tool results; có minh chứng lỗi/timeout bằng mock provider |
| 3 – MCP & Tools | `services/mcp_tools/` | MCP SDK; Ping, DNS Lookup, Check Port; Streamable HTTP; kiểm tra tham số, đích được phép và timeout; MCP Inspector | List/call được ba công cụ qua MCP thật; từ chối đầu vào ngoài phạm vi; có kết quả thực tế trong lab |
| 4 – AI Agent | `services/agent/` | Nhận câu hỏi; lấy plan từ G2; kiểm tra tên/tham số; gọi G3 bằng MCP Client SDK; gửi results về G2; trả SSE cho UI; xử lý tool không phản hồi | Một lượt hỏi đáp xuyên suốt bằng LLM và MCP thật; công cụ lỗi thì nói rõ giới hạn dữ liệu, không bịa kết quả |
| 5 – Security & Integration | `infra/`, kiểm thử chung | TLS client/server mẫu; chứng chỉ thử nghiệm; đối chiếu Wireshark trước/sau mã hóa; thử chứng chỉ không hợp lệ; kiểm tra API Key; chủ trì tích hợp | Demo TLS riêng có minh chứng; tổng hợp kết quả luồng chung; từng nhóm tự sửa module của mình |

## 2. Checklist chung trước khi làm

- [ ] Nhận Starter Kit và đọc README, API Contract.
- [ ] Mỗi nhóm chạy được module độc lập và biết phần nào đang là mock.
- [ ] Leader phân công từng task cho một người chịu trách nhiệm chính.
- [ ] G2 có model, API Key/quyền truy cập và hạn mức thử.
- [ ] G3 có đích lab được phép, địa chỉ thật và cổng dùng thử; không dùng hostname/IP fixture làm thiết bị thật.
- [ ] G3/G4 chốt MCP SDK/phiên bản, URL `/mcp`, schema và cách ánh xạ ToolResult.
- [ ] G5 có công cụ tạo chứng chỉ và bắt gói; chuẩn bị ứng dụng TLS mẫu riêng.
- [ ] PM và leader xác nhận điều kiện còn thiếu, thời điểm cần hỗ trợ.

## 3. Checklist theo nhóm

### Nhóm 1 – Frontend

- [ ] Dùng giao diện có sẵn; không bắt buộc React/TypeScript.
- [ ] Gửi JSON `{question}` đến `POST /api/v1/chat`.
- [ ] Đọc SSE với fetch POST, nối delta theo đúng thứ tự.
- [ ] Hiển thị kết quả Ping, DNS, Check Port và thông báo lỗi.
- [ ] Hiển thị rõ mock/thật theo dữ liệu và cấu hình đã thống nhất khi tích hợp.
- [ ] Thử dữ liệu stream bị chia chunk và luồng kết thúc thiếu `done`.
- [ ] Kết nối Agent trong demo chung.

### Nhóm 2 – LLM Gateway

- [ ] Chỉ tích hợp một mô hình được phép sử dụng.
- [ ] `/v1/plan` nhận question/allowed_tools, trả tối đa 3 tool calls đúng schema.
- [ ] Chỉ đề xuất công cụ đã triển khai; G2 không tự thực thi công cụ mạng.
- [ ] `/v1/answer` nhận question/results, trả SSE delta/usage/done hoặc error.
- [ ] Dùng mock provider để minh họa lỗi tạm thời, retry hữu hạn và timeout; không cố tạo lỗi trên API trả phí.
- [ ] Không tự phát lại nội dung khi đã stream một phần.
- [ ] API Key nằm trong biến môi trường backend; không xuất hiện trong Git, UI, ảnh/log minh chứng.

### Nhóm 3 – MCP Server & Network Tools

- [ ] Dùng MCP SDK thật; `/mock/rpc` không được tính là MCP hoàn chỉnh.
- [ ] Triển khai `ping_host`, `dns_lookup`, `check_port`.
- [ ] Streamable HTTP là kênh tích hợp bắt buộc; stdio là phần tìm hiểu thêm trong phạm vi giao việc này.
- [ ] Kiểm tra kiểu/giá trị tham số, đích sau phân giải, allowlist và timeout.
- [ ] Không ghép đầu vào người dùng vào shell command.
- [ ] MCP Inspector list/call thành công; kiểm thử đầu vào sai và ngoài phạm vi.
- [ ] `read_log` chỉ là mở rộng; fixture cũ được giữ để tham khảo.

### Nhóm 4 – AI Agent

- [ ] Tận dụng workflow có sẵn, chỉ xử lý từng lượt hỏi đáp.
- [ ] Gọi G2 lập kế hoạch và tạo câu trả lời; MCP Client SDK gọi G3.
- [ ] Kiểm tra công cụ được phép và tham số; tối đa 3 tool calls cho mỗi câu hỏi.
- [ ] Đặt timeout hữu hạn khi chờ service/công cụ; báo lỗi hoặc thiếu dữ liệu rõ ràng.
- [ ] Trả meta/tool events/delta/usage/error/done theo Contract.
- [ ] Không có công cụ thay đổi cấu hình mạng.
- [ ] Thay nhãn mô phỏng đúng khi chuyển sang nguồn thật; không fallback âm thầm sang mock.

### Nhóm 5 – Security & Integration

- [ ] Có ứng dụng Client/Server mẫu để so sánh kết nối trước/sau TLS.
- [ ] Tạo chứng chỉ thử nghiệm và cấu hình client kiểm tra chứng chỉ/hostname.
- [ ] Chứng chỉ không được tin cậy hoặc sai hostname phải bị từ chối; không dùng tắt verification để báo đạt.
- [ ] Bắt lưu lượng của ứng dụng mẫu được phép, không chụp khóa hoặc dữ liệu nhạy cảm.
- [ ] Kiểm tra API Key/private key không nằm trong mã nguồn và minh chứng.
- [ ] Chủ trì lịch nối module và kiểm thử demo; mỗi nhóm kết nối, sửa lỗi phần mình.
- [ ] HTTPS cho WebApp và Docker chỉ làm nếu còn thời gian; không thay thế bài thực hành TLS riêng.

## 4. Mốc thực hiện và kết quả cần thấy

| Ngày | Kết quả |
|---|---|
| 30/11 | Nhận bộ khung, chạy thử, ghi điều kiện kỹ thuật còn thiếu |
| 01/12 | Leader nộp bảng phân công; chốt API/MCP SDK, model, lab target và kịch bản demo |
| 02/12 | Demo độc lập chức năng chính; nối thử từng cặp; ưu tiên một công cụ chạy xuyên suốt |
| 03/12 | Một luồng UI → Agent → LLM thật → MCP thật → UI; sửa lỗi, hoàn thiện ba công cụ và minh chứng |
| 04/12 | Demo chung; mỗi nhóm trình bày 5–10 phút, giải thích công nghệ và phần tự làm |

## 5. Bảng kế hoạch leader điền

Mỗi task có một người chịu trách nhiệm chính. Các thành viên khác có thể hỗ trợ.

| Mã task | Công việc / đầu ra | Người phụ trách | Hạn | Phụ thuộc / mock dùng tạm | Điều kiện đạt | Trạng thái / link |
|---|---|---|---|---|---|---|
| Gx-01 | | | | | | |
| Gx-02 | | | | | | |
| Gx-03 | | | | | | |

Trạng thái: Chưa làm / Đang làm / Bị chặn / Hoàn thành. Chỉ đánh dấu hoàn thành khi leader kiểm tra được mã nguồn, cách chạy và minh chứng.

Báo cáo ngắn hằng ngày: task đã xong; task đang làm; bước tiếp theo; vướng mắc; cần ai hỗ trợ trước khi nào; link mã nguồn/minh chứng.

## 6. Bàn giao mỗi nhóm

- [ ] Mã nguồn trong đúng thư mục.
- [ ] README: môi trường, lệnh chạy, biến môi trường, ví dụ input/output, cách kiểm thử.
- [ ] Minh chứng thực hiện ghi rõ mock/thật và kết quả Pass/Fail/Chưa chạy.
- [ ] Tóm tắt kiến thức và cách hoạt động của module.
- [ ] AI_LOG ngắn: AI hỗ trợ gì, đã sửa gì và kiểm chứng thế nào.
- [ ] Demo 5–10 phút; thành viên giải thích được phần phụ trách.
- [ ] Các lỗi còn tồn tại và hướng xử lý được ghi rõ.

## 7. Tiêu chí nghiệm thu chung

| Hạng mục | Đạt khi |
|---|---|
| Module độc lập | Chạy theo README, có ví dụ và xử lý trường hợp lỗi chính |
| LLM | Có minh chứng gọi mô hình thật, Tool Calling và Streaming |
| MCP | SDK/Inspector thật; ba công cụ list/call được trong môi trường được phép |
| Sản phẩm chung | Ít nhất một câu hỏi chạy từ UI qua Agent, LLM thật, MCP thật rồi trả lời dựa trên kết quả công cụ |
| TLS riêng | Kết nối mã hóa, đối chiếu Wireshark và chứng chỉ không hợp lệ bị từ chối |
| Trung thực / giải thích | Phân biệt mock/thật; không bịa phép đo; thành viên hiểu phần mình làm |

Nếu API/môi trường bên ngoài gián đoạn vào ngày demo, có thể trình bày minh chứng chạy thật đã ghi trước và demo mock có gắn nhãn. PM ghi nhận đúng phần đã kiểm chứng; **không coi mock là tích hợp thật**, không tự đánh dấu Pass phần chưa chạy.

## 8. Không bắt buộc trong đợt này

React/TypeScript, database, đăng nhập/phân quyền người dùng, lưu lịch sử dài hạn, Multi-Agent, RAG, cloud, CI/CD, Docker/HTTPS WebApp, read_log, stdio, báo cáo hiệu năng chuyên sâu và bộ kiểm thử OWASP đầy đủ.

## 9. Quy tắc phối hợp

- Không tự ý đổi API Contract; thay đổi ảnh hưởng nhóm khác phải được PM và nhóm liên quan thống nhất.
- Không sửa chéo module khi chưa thống nhất; gửi lỗi kèm input, expected/actual và cách tái hiện.
- Chỉ thao tác trên thiết bị lab được phép; không thay đổi cấu hình mạng.
- Không commit API Key/private key và không gửi bí mật vào AI.
- Nhóm 5 điều phối tích hợp, không chịu trách nhiệm làm thay hoặc sửa toàn bộ module.
- PM chốt phạm vi, giải quyết phụ thuộc liên nhóm và xác nhận kết quả.

