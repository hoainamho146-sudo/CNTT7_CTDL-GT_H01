# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Hồ Hữu Hoài Nam
- **Lớp:** CNTT7
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** Window
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_o_to |O(n) |Duyệt qua danh sách một lần để tìm ô tô có mã phiếu sửa ma_phieu |
| loc_trung |O(n^2) |Với mỗi ô tô trong danh sách, ta kiểm tra xem mã phiếu sửa của nó có trong danh sách kết quả hay không, điều này tốn thời gian O(n) trong trường hợp xấu nhất|
| goi_het |O(n) |Duyệt qua danh sách một lần để gọi từng ô tô vào khoang sửa|

## 4.2. Hàng ô tô chờ sửa

> Chấm trực tiếp trên file autofix/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch sửa chữa có nút Hoàn tác

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [x] huy_sua
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [ ] dat_sua, huy_sua xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file autofix/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
