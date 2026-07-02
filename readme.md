# API Tra cứu lịch sử thanh toán

## Phần 1. Phân tích & Đề xuất đa giải pháp

### 1. Input

API

GET /orders/{order_id}/payment

Trong đó:

- order_id là Path Parameter.
- Kiểu dữ liệu: int.

Ví dụ:

```
GET /orders/1/payment
```

---

### 2. Output

#### Thành công

HTTP Status: **200 OK**

Ví dụ:

```json
{
    "id": 1,
    "code": "SP001",
    "payment_status": "PAID",
    "method": "BANK_TRANSFER"
}
```

---

#### Không tìm thấy đơn hàng

HTTP Status: **404 Not Found**

```json
{
    "detail": "Order not found."
}
```

---

#### Lỗi hệ thống

HTTP Status: **500 Internal Server Error**

```json
{
    "detail": "Internal server error."
}
```

---

# Giải pháp 1: Dùng List

Dữ liệu lưu dưới dạng List.

Ví dụ:

```python
orders = [
    {...},
    {...}
]
```

Muốn tìm đơn hàng phải duyệt lần lượt từng phần tử.

```python
for order in orders:
    if order["id"] == order_id:
        ...
```

Độ phức tạp:

O(n)

---

# Giải pháp 2: Dùng Dict

Dữ liệu lưu dưới dạng Dict.

Ví dụ:

```python
orders = {
    1: {...},
    2: {...}
}
```

Tra cứu trực tiếp.

```python
order = orders[order_id]
```

Hoặc

```python
if order_id in orders:
```

Độ phức tạp:

O(1)

---

# Phần 2. So sánh giải pháp

| Tiêu chí | Duyệt List | Dùng Dict |
|----------|------------|------------|
| Tốc độ tìm kiếm | O(n) | O(1) |
| Bộ nhớ tiêu hao | Thấp hơn | Cao hơn một chút |
| Độ dễ hiểu | Dễ | Dễ |
| Khả năng bảo trì | Trung bình | Cao |
| Khả năng mở rộng | Không tốt với dữ liệu lớn | Rất tốt |
| Phù hợp | Dữ liệu nhỏ | Dữ liệu lớn |

---

# Kết luận

Đối với hệ thống phát sinh hàng chục nghìn đơn hàng mỗi ngày, cấu trúc Dict là lựa chọn tối ưu hơn.

Lý do:

- Tra cứu theo khóa rất nhanh (O(1)).
- Giảm thời gian phản hồi API.
- Phù hợp với hệ thống có lượng dữ liệu lớn.
- Dễ mở rộng khi số lượng đơn hàng tăng lên.

---

# Phần 3. Xử lý ngoại lệ

## Bẫy 1

Nếu order_id không tồn tại:

```python
raise HTTPException(...)
```

Trả về:

- HTTP 404
- Thông báo "Order not found."

---

## Bẫy 2

Toàn bộ đoạn xử lý được đặt trong:

```python
try:
    ...
except Exception:
```

Nếu có lỗi hệ thống như:

- ZeroDivisionError
- TypeError
- KeyError
- ValueError

API sẽ trả về:

```json
{
    "detail": "Internal server error."
}
```

Thay vì để FastAPI trả về Stack Trace hoặc thông tin nội bộ của chương trình ra phía người dùng.

Điều này giúp hạn chế rò rỉ thông tin hệ thống và đáp ứng yêu cầu bảo mật của OWASP A05.