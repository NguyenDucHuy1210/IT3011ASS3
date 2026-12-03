# PHÂN TÍCH BÀI TẬP VNPAY - ĐỐI SOÁT CUỐI NGÀY

## 1. Phân tích đầu vào và đầu ra

### 1.1. Hàm summary

Đầu vào:

- Một sổ giao dịch.
- Mỗi giao dịch có dạng `[mã giao dịch, số tiền]`.

Đầu ra:

- Số lượng giao dịch.
- Tổng số tiền của các giao dịch.

Trường hợp đặc biệt:

- Sổ rỗng: số lượng bằng 0 và tổng tiền bằng 0.

---

### 1.2. Hàm money

Đầu vào:

- Một số tiền nguyên dương.

Đầu ra:

- Chuỗi tiền có dấu chấm ngăn cách hàng nghìn và có ký tự `đ`.

Ví dụ:

```text
4299000