# SRS – Demo NetOps Assistant

## Mục tiêu và phạm vi

Thực hiện 30/11–04/12/2026: nghiên cứu công nghệ lập trình mạng cho AI, thực hành được và giải thích được một demo trợ lý chẩn đoán mạng. [Checklist giao leader](00_HANDOFF_CHECKLIST.md) là phạm vi giao việc hiện hành. Tài liệu không khẳng định thay thế đề bài gốc của giảng viên.

## Yêu cầu bắt buộc

| ID | Yêu cầu | Owner |
|---|---|---|
| FR-01 | UI HTML/CSS/JS gửi câu hỏi, hiển thị SSE, kết quả công cụ, tiến trình và lỗi | G1 |
| FR-02 | Một LLM thật; Tool Calling qua /v1/plan; câu trả lời Streaming qua /v1/answer | G2 |
| FR-03 | Minh họa retry hữu hạn và timeout, giữ API Key trong môi trường backend | G2 |
| FR-04 | MCP SDK thật, ba công cụ Ping/DNS/Check Port, Streamable HTTP, MCP Inspector | G3 |
| FR-05 | Agent xử lý một lượt hỏi đáp: plan → kiểm tra → tools → answer → SSE | G4 |
| FR-06 | Tối đa 3 tool calls/câu hỏi; timeout hữu hạn; báo lỗi/thiếu dữ liệu, không bịa kết quả | G4 |
| FR-07 | Thực hành Client/Server TLS riêng, Wireshark trước/sau, từ chối chứng chỉ không hợp lệ | G5 |
| FR-08 | Một luồng sản phẩm chung có LLM thật và MCP thật; các nhóm cùng sửa lỗi tích hợp | G5 điều phối |
| FR-09 | Mã nguồn, README, minh chứng, tóm tắt kiến thức, AI_LOG, demo/vấn đáp | Tất cả |

## Giới hạn chung

- Bộ khung hiện là mock, có chế độ độc lập và connected để các nhóm làm song song.
- API Chat v0.1 nhận một câu hỏi tối đa 2.000 ký tự, không có session/history server.
- Chỉ kiểm tra đích lab được phép; validate input, giới hạn timeout; không shell tùy ý và không có công cụ ghi cấu hình.
- SSE theo Contract; UI phải nhận được frame chia chunk và nhận biết luồng kết thúc thiếu done.
- Không commit/hiển thị bí mật; nhãn mock/thật và minh chứng phải phản ánh nguồn dữ liệu thực tế.
- Không đặt SLA/token/chi phí giả định; chưa đo thì ghi chưa đo hoặc null.

## Phần mở rộng

Không bắt buộc React, đăng nhập, database, lịch sử lâu dài, Multi-Agent, CI/CD, cloud, Docker/HTTPS WebApp, read_log, stdio hay báo cáo hiệu năng/bảo mật chuyên sâu. TLS riêng vẫn bắt buộc dù WebApp không có HTTPS.

## Demo tối thiểu

Người dùng hỏi về một máy chủ lab đã thống nhất. Agent nhận kế hoạch từ LLM, gọi ít nhất một công cụ qua MCP thật, rồi trả lời dựa trên kết quả và hiển thị trên UI. Ba công cụ được kiểm chứng độc lập. Thử thêm một trường hợp công cụ không phản hồi hoặc đích không được phép; không kết luận thành công khi thiếu dữ liệu.

