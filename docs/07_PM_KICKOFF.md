# PM – Kickoff và lịch 5 ngày

**Thời gian giao việc: 30/11–04/12/2026.** Tài liệu này thay lịch 10 ngày trước đó. Dùng [Checklist giao leader](00_HANDOFF_CHECKLIST.md) khi phổ biến nhiệm vụ.

## Chốt trước khi phát triển

- [ ] Leader, thành viên, số giờ khả dụng và đầu mối liên nhóm.
- [ ] Mỗi nhóm đã chạy được snapshot mock, hiểu phần chưa có triển khai thật.
- [ ] G2 có model/quyền sử dụng/API Key và hạn mức thử.
- [ ] G3 có target lab được phép; chốt host/IP/cổng, tình huống thành công và thất bại.
- [ ] G3/G4 chốt MCP SDK/phiên bản, Streamable HTTP /mcp và ToolResult; G2 nhận schema thống nhất.
- [ ] G5 có công cụ tạo chứng chỉ/bắt gói và ứng dụng Client/Server mẫu sẽ sử dụng.
- [ ] Repo và quyền truy cập đã sẵn sàng; leader nộp bảng owner/hạn/đầu ra.
- [ ] Nếu đề bài gốc có yêu cầu bổ sung, xác nhận trước khi đổi phạm vi; không âm thầm quay lại backlog cũ.

## Mốc phối hợp

| Ngày | Bàn giao cần thấy |
|---|---|
| 30/11 | Nhận kit, chạy thử, xác nhận điều kiện còn thiếu |
| 01/12 | Phân công cá nhân; chốt contract/SDK/model/lab target/kịch bản demo |
| 02/12 | Chức năng chính demo độc lập; thử từng cặp; ưu tiên một tool chạy xuyên suốt |
| 03/12 | Một luồng UI–Agent–LLM thật–MCP thật; hoàn thiện ba tool, sửa lỗi, chuẩn bị hồ sơ/TLS |
| 04/12 | Demo chung; mỗi nhóm 5–10 phút, báo cáo và vấn đáp |

Không chờ tất cả module hoàn thành mới nối. Dùng mock có nhãn cho phần chưa sẵn sàng, đồng thời ghi rõ chưa đạt tích hợp thật. G5 chủ trì thử nối từ 02/12; chủ module sửa lỗi của mình.

## Quản lý phạm vi và thay đổi

Không yêu cầu React, đăng nhập, database, Docker/HTTPS WebApp, read_log, stdio, CI/cloud hoặc báo cáo chuyên sâu. Ưu tiên luồng thật tối thiểu và TLS riêng.

Thay đổi API: ghi lý do, field/endpoint thay đổi, nhóm ảnh hưởng và cách kiểm thử; PM cùng nhóm tiêu thụ thống nhất trước khi sửa. Không thêm quy trình RFC dài cho thay đổi nhỏ.

Leader báo task, bằng chứng, blocker và thời điểm cần hỗ trợ mỗi ngày. Nếu thiếu API/môi trường, xử lý sớm và ghi trạng thái thật; không tự thay bằng số liệu mô phỏng để báo đạt.

