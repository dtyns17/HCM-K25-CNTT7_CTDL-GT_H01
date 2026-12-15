# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên:**  Đặng Đức Tín
- **Lớp:** CNTT7
- **Link repository:** https://github.com/dtyns17/HCM-K25-CNTT7_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.15.2

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_thu_cung |O(n) |Vòng lặp for duyệt tuyến tính tối đa qua toàn bộ phần tử của danh sách |
| loc_trung |O(n^2) |Vòng lặp for chạy n lần,mỗi lần kiểm tra not in ket_qua tốn thêm O(n) |
| goi_het |O(n^2) |Vòng lặp while chạy n lần, mỗi lần gọi pop(0) làm dịch chuyển toàn bộ phần tử còn lại |

## 4.2. Hàng thú cưng chờ tắm

> Chấm trực tiếp trên file petjoy/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch spa có nút Hoàn tác

> Chấm trực tiếp trên file petjoy/lich_spa.py.

- [ ] huy_spa
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file petjoy/lich_spa.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_spa, huy_spa xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file petjoy/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
PJJP

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Hàm thiếu trường hợp cơ sở len(ma) == 0, nên chuỗi đối xứng độ dài chẵn cắt dần hai đầu sẽ giảm về chuỗi rỗng "" và gây lỗi truy cập.
