from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# Dữ liệu ban đầu
orders_list = [
    {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
]

# Chuyển List -> Dict để tra cứu nhanh
orders = {}

for order in orders_list:
    orders[order["id"]] = order


@app.get(
    "/orders/{order_id}/payment",
    status_code=status.HTTP_200_OK,
    tags=["Orders"]
)
def get_payment(order_id: int):

    try:

        if order_id not in orders:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found."
            )

        order = orders[order_id]

        return {
            "id": order["id"],
            "code": order["code"],
            "payment_status": order["payment_status"],
            "method": order["method"]
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error."
        )