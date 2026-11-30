# Kiểm thử và nghiệm thu demo – 04/12/2026

Phạm vi hiện hành: [Checklist giao leader](00_HANDOFF_CHECKLIST.md). Không yêu cầu sản phẩm thương mại; không dùng điều kiện auth/Docker/HTTPS WebApp/stdio/read_log của kế hoạch cũ để chặn nghiệm thu.

## Bảng nghiệm thu

| ID | Tình huống | Điều kiện đạt | Owner |
|---|---|---|---|
| T01 | Chạy mới theo README | Module chạy được, cấu hình/mock rõ ràng | Mỗi nhóm |
| T02 | UI gửi câu hỏi | Có trạng thái xử lý, câu trả lời theo luồng và tool result | G1/G4 |
| T03 | SSE bị chia chunk | Nội dung UTF-8 và thứ tự đúng; hỗ trợ LF/CRLF/CR; thiếu done thì báo gián đoạn | G1 |
| T04 | LLM Tool Calling + Streaming | Có minh chứng dùng model thật, plan đúng schema, answer nhận tool results | G2 |
| T05 | Lỗi tạm thời/timeout | Minh họa bằng mock provider; retry hữu hạn, timeout có điểm dừng; không replay phần stream đã phát | G2 |
| T06 | MCP Inspector | MCP SDK thật; Streamable HTTP; list/call được ba tool | G3 |
| T07 | Ping/DNS/Check Port | Có kết quả đo trong lab; phân biệt closed/unreachable/lỗi, không bịa | G3 |
| T08 | Input sai hoặc đích ngoài lab | Từ chối, không thực thi đến đích ngoài phạm vi | G3/G4 |
| T09 | Công cụ không phản hồi | Có timeout hữu hạn; UI/answer thể hiện lỗi hoặc thiếu dữ liệu | G3/G4/G1 |
| T10 | Luồng chung | Một câu hỏi từ UI qua Agent, LLM thật, MCP thật; câu trả lời phù hợp tool result | G5 chủ trì, mọi nhóm |
| T11 | Client/Server TLS riêng | Kết nối mã hóa hoạt động, đối chiếu lưu lượng trước/sau bằng Wireshark | G5 |
| T12 | Cert không hợp lệ | Client từ chối CA không tin cậy hoặc sai hostname; không tắt verification | G5 |
| T13 | Bí mật | Không có API Key/private key trong source, UI, ảnh hoặc log bàn giao | Mọi nhóm |
| T14 | Trình bày | Có README, kiến thức, AI_LOG, minh chứng; thành viên giải thích được phần phụ trách | Mọi nhóm |

Ba công cụ được xác minh độc lập; luồng chung ban đầu chỉ cần dùng ít nhất một công cụ thật. Bộ khung smoke test không thay thế T04/T06/T07/T10/T11/T12.

## Ghi kết quả thực tế

| ID | Input / môi trường / mock hay thật | Expected | Actual | Pass / Fail / Chưa chạy | Link minh chứng / người phụ trách |
|---|---|---|---|---|---|
| Txx | | | | | |

Mỗi lỗi ghi cách tái hiện và owner module. G5 điều phối danh sách lỗi, từng nhóm tự sửa. Không điền kết quả dự kiến vào cột Actual.

## Khi có gián đoạn bên ngoài

Nếu model/API hoặc lab gặp sự cố vào ngày demo, trình bày minh chứng chạy thật đã ghi nhận trước và có thể dùng mock gắn nhãn để minh họa. Ghi rõ phần nào đã xác minh, phần nào chưa. Không biến mock thành Pass cho LLM/MCP/tích hợp thật; PM quyết định ghi nhận dựa trên bằng chứng.

## Phần tùy chọn

HTTPS WebApp, Docker Compose, auth, stdio, read_log, CI/CD, benchmark chi phí/TTFT và bảng OWASP đầy đủ chỉ ghi nhận bổ sung. Không bắt buộc hoàn thiện các phần này để demo đạt phạm vi 5 ngày.

