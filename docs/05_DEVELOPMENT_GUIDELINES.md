# Quy chuẩn phát triển

## Git và ownership

Dùng một monorepo (PM tạo, chưa được tạo từ bộ kit này). Nhánh chính `main` được bảo vệ; mỗi nhóm làm branch `g1/<task-id>-...` tới `g5/...`; pull request có review trưởng nhóm và test. Đặt CODEOWNERS theo tài khoản thật sau kickoff. Không đưa secret vào Git. Thư mục chung `shared/`, `contracts/`, `docs/`, `scripts/`, `tests/` cần PM duyệt khi đổi hợp đồng hoặc test liên module. Không cập nhật contract riêng lẻ. Các nhóm có thể chạy module độc lập từ snapshot chung.

## Checklist mỗi PR

- [ ] Nêu task ID, phạm vi và thay đổi.
- [ ] Không phá interface hiện có; nếu thay đổi có version, review và migration.
- [ ] Chạy unit test/contract test liên quan.
- [ ] Có ví dụ hoặc minh chứng, cập nhật README.
- [ ] Không log key, raw credential, dữ liệu mạng nội bộ chưa được phép.
- [ ] Có AI_LOG cho phần AI hỗ trợ; tự kiểm chứng, có thể giải thích.

## Mẫu AI_LOG.md

| Ngày | Công cụ/phiên bản | Prompt quan trọng (đã bỏ bí mật) | Phần AI hỗ trợ | Sai sót/phần sửa | Cách kiểm chứng |
|---|---|---|---|---|---|
| | | | | | |

Không gửi log nội bộ có dữ liệu cá nhân, secret hay thông tin nhạy cảm ra ngoài. Kiểm tra code sinh bởi AI; không tin output công cụ nếu chưa xác minh. Tất cả kiểm thử mạng trong sandbox/phòng lab được cho phép. Không tự động thực hiện thay đổi cấu hình.

## Báo cáo mỗi ngày

Nhóm, ngày, task ID; đã hoàn thành (link PR/test), đang thực hiện, tiếp theo, blocker, hỗ trợ cần từ PM. Phân biệt hoàn thành code với hoàn thành kiểm thử/nghiệm thu. Khi contract lệch, ghi expected/actual và request_id, không sửa chéo module khác.
