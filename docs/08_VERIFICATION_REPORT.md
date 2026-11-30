# Báo cáo xác minh bản bàn giao – 30/11/2026

## Phạm vi đã hoàn thiện

- Đồng bộ README, SRS, kiến trúc, Contract, phân công, nghiệm thu, kickoff và hướng dẫn infra theo lịch 30/11–04/12/2026.
- Bổ sung docs/00_HANDOFF_CHECKLIST.md: bảng giao leader, checklist nhóm, mẫu phân công, mốc phối hợp và tiêu chí đạt.
- Chuyển React/auth/database/Docker/HTTPS WebApp/read_log/stdio và yêu cầu chuyên sâu sang mở rộng; giữ TLS Client/Server riêng.
- Giữ tương thích endpoint/schema fixture v0.1; bốn tool mock vẫn có sẵn, ba tool thật là bắt buộc.
- Sửa UI đọc SSE theo dòng LF/CRLF/CR, xử lý dấu xuống dòng và UTF-8 bị chia chunk; vẫn báo lỗi nếu stream thiếu done.
- Frontend/Agent từ chối mode ngoài mock/connected khi khởi động; không còn âm thầm trả mock khi cấu hình real hoặc gõ sai.

## Môi trường kiểm tra hiện tại

Windows, Python 3.10.9; FastAPI 0.141.1; uvicorn 0.52.4; HTTPX 0.28.1; Pydantic 2.13.5; Node.js v24.15.0.

Đây là môi trường có sẵn trên máy, **không phải môi trường Python 3.13 cùng toàn bộ phiên bản pin trong requirements.txt**. Không cài/đổi gói Python toàn cục trong lần chỉnh sửa này. Có cảnh báo deprecation của FastAPI/Starlette TestClient với HTTPX; các test vẫn chạy qua.

Báo cáo bản cũ ghi nhận kiểm tra Linux với Python 3.13.5, FastAPI 0.128.2, uvicorn 0.48.0, HTTPX 0.28.1 và Node.js 22.16.0. Các kết quả lịch sử đó không được tính là kiểm chứng lại cho mã đã chỉnh.

## Kết quả thực tế

| Kiểm tra | Kết quả | Phạm vi |
|---|---|---|
| python -m unittest discover -s tests -v | PASS: 6/6 | 5 ca độc lập/fixture và 1 ca cấu hình gồm 4 subcase Frontend/Agent với real và mode gõ sai |
| node --test tests/test_frontend_stream.cjs | PASS: 5/5 | LF, CRLF, CR, UTF-8 chia từng byte, thiếu done và tool output/multiline data |
| python scripts/smoke_test.py | PASS: 8 nhóm kiểm tra | Health/HTML; 4 kịch bản mock; từ chối input tool ngoài phạm vi; chat rỗng; LLM service dừng |
| Phân tích cú pháp Python | PASS | ast.parse cho source Python |
| JSON/schema fixture | PASS | JSON hợp lệ, tool_schemas.json khớp TOOLS runtime |
| Liên kết Markdown nội bộ | PASS | README, docs/*.md và infra/README.md trỏ tới file tồn tại |
| docker compose config --quiet | PASS cấu hình | Có cảnh báo không đọc được config Docker của người dùng; không chạy container |

Hai lỗi đã có kiểm thử tái hiện thất bại trước khi sửa và kiểm thử qua sau khi sửa. Smoke test vẫn thử read_log như một fixture tham khảo ngoài phạm vi ba công cụ bắt buộc.

## Chưa kiểm chứng

- Chưa chạy lại bằng Python 3.13 và đúng toàn bộ requirements pin trên máy hiện tại.
- Chưa xác minh UI trực tiếp trong trình duyệt: browser access host không kết nối; cửa sổ Edge đang thu nhỏ và API điều khiển hiện tại không mở được trạng thái. Kiểm thử JavaScript dùng Node VM với DOM/fetch giả lập, không thay thế kiểm tra trình duyệt.
- Chưa chạy Docker container: Docker Engine chưa hoạt động trong môi trường hiện tại.
- Chưa gọi LLM thật; không có số đo token/chi phí/TTFT thật.
- Chưa triển khai MCP SDK/Inspector thật hoặc công cụ mạng thật; /mock/rpc chỉ là fixture.
- Chưa triển khai bài TLS Client/Server và minh chứng Wireshark.
- Việc publish mã lên GitHub được thực hiện riêng sau bước kiểm thử này; trạng thái và lịch sử commit xem tại repo. Publish không thay thế nghiệm thu chức năng thật.

LLM/MCP/TLS thật là đầu ra được giao cho nhóm, không phải tính năng hoàn thành của bộ khung. Không dùng kết quả mock để báo đã đạt các phần đó.

