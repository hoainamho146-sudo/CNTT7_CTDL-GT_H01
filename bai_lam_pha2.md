# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Hồ Hữu Hoài Nam
- **Lớp:** CNTT7
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://gemini.google.com/app/b072e9fb1a23bd43

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.02s

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp                                      | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ----------------------------------------------- | ----------------------- | ---------------- |
| TH1. Hàng rỗng                                  | Đúng                    |                  |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng       | Đúng                    |                  |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng                    |                  |
| TH4. Mã phiếu sửa không có trong hàng           | Đúng                    |                  |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu) |
| ------------------------------------------------------ | ---------------------- | --------------- |
| Tìm node có giá trị value                              |   O(n)                 |Trong trường hợp xấu nhất phải duyệt qua tối đa n node từ đầu hàng để tìm giá trị value hoặc xác nhận không có.                                  |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |   O(1)                 |Chỉ cần cập nhật lại vài liên kết con trỏ (next, head, tail) và giảm biến đếm kích thước trong thời gian hằng số.                           |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vẫn là O(n) trong trường hợp xấu nhất vì tìm kiếm theo giá trị (value) trên danh sách liên kết đôi vẫn phải duyệt tuần tự qua các node. Danh sách liên kết đôi chỉ giúp truy cập node đứng trước trong O(1) khi đã có tham chiếu trực tiếp tới node cần xoá.
