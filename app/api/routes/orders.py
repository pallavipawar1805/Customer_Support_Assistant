from fastapi import APIRouter

router = APIRouter()


@router.get("/orders/{order_id}")
def get_order(order_id: str):
    orders = {
        "1001": {
            "order_id": "1001",
            "customer": "Pallavi",
            "status": "Shipped",
            "delivery_date": "31 July"
        },
        "1002": {
            "order_id": "1002",
            "customer": "Rahul",
            "status": "Delivered",
            "delivery_date": "28 July"
        },
        "1003": {
            "order_id": "1003",
            "customer": "Anita",
            "status": "Processing",
            "delivery_date": "2 August"
        }
    }

    return orders.get(
        order_id,
        {
            "error": "Order not found"
        }
    )