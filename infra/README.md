# Nhóm 5 – TLS và điều phối tích hợp

## Bắt buộc trong đợt 30/11–04/12/2026

1. Bổ sung ứng dụng Client/Server mẫu trong thư mục này, có hướng dẫn chạy.
2. Tạo chứng chỉ thử nghiệm; client xác minh chứng chỉ và hostname.
3. Minh họa kết nối trước/sau TLS bằng Wireshark trên lưu lượng mẫu được phép.
4. Thử chứng chỉ không hợp lệ; không tắt verification để cho test qua.
5. Kiểm tra API Key/private key trong source, UI và minh chứng.
6. Điều phối thử nối module từ 02/12 và chạy luồng chung vào 03/12.

Các ứng dụng TLS mẫu và minh chứng chưa được cung cấp trong starter; đây là đầu ra G5 cần thực hiện. Có thể dùng dữ liệu tổng hợp. Không commit private key hay dữ liệu nhạy cảm. Mỗi nhóm tự kết nối/sửa module mình; G5 không phải sửa toàn bộ hệ thống.

## Tùy chọn: Docker/HTTPS cho WebApp

compose.yaml và Dockerfile là cấu hình dev tham khảo cho 4 service mock. Chỉ expose UI ở 127.0.0.1:3000; chưa có TLS/auth hay healthcheck trong Compose.

Nếu có Docker Engine chạy được: chạy docker compose config --quiet rồi docker compose up --build từ thư mục gốc. Chưa xác minh chạy container trong lần bàn giao hiện tại.

Nếu làm reverse proxy HTTPS, không buffer SSE. Docker, HTTPS WebApp, auth và network policies không phải điều kiện nghiệm thu bắt buộc của phạm vi 5 ngày. HTTPS WebApp không thay bài TLS Client/Server riêng. Không public starter ra Internet.

Xem ../docs/00_HANDOFF_CHECKLIST.md và ../docs/06_ACCEPTANCE.md.

