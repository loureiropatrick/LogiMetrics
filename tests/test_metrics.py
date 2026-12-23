import pandas as pd

from src.metrics import (
    delivery_kpis,
    freight_summary,
    freight_by_state,
    monthly_orders,
    review_summary,
)


def test_delivery_kpis_uses_delivered_orders_for_delivery_metrics():
    orders = pd.DataFrame({
        "order_id": ["a", "b", "c"],
        "order_status": ["delivered", "delivered", "canceled"],
        "delivery_days": [5.0, 8.0, float("nan")],
        "delivered_on_time": [True, False, pd.NA],
    })
    result = delivery_kpis(orders)
    assert result["total_orders"] == 3
    assert result["delivered_orders"] == 2
    assert result["on_time_rate"] == 50.0
    assert result["average_delivery_days"] == 6.5
    assert result["late_orders"] == 1


def test_monthly_orders_groups_by_purchase_month():
    orders = pd.DataFrame({
        "order_id": ["a", "b", "c"],
        "order_purchase_timestamp": pd.to_datetime(["2017-01-02", "2017-01-15", "2017-02-01"]),
    })
    assert monthly_orders(orders)["orders"].tolist() == [2, 1]


def test_freight_summary_aggregates_by_order():
    items = pd.DataFrame({
        "order_id": ["a", "a", "b"],
        "price": [100.0, 50.0, 50.0],
        "freight_value": [10.0, 5.0, 15.0],
    })
    result = freight_summary(items)
    assert result["total_freight"] == 30.0
    assert result["average_freight_per_order"] == 15.0
    assert result["freight_share_pct"] == 15.0


def test_freight_by_state_uses_customer_state():
    items = pd.DataFrame({"order_id": ["a", "b"], "freight_value": [10.0, 20.0]})
    orders = pd.DataFrame({"order_id": ["a", "b"], "customer_id": ["c1", "c2"]})
    customers = pd.DataFrame({"customer_id": ["c1", "c2"], "customer_state": ["RJ", "SP"]})
    result = freight_by_state(items, orders, customers)
    assert set(result["customer_state"]) == {"RJ", "SP"}


def test_review_summary_compares_on_time_and_late_orders():
    orders = pd.DataFrame({
        "order_id": ["a", "b"],
        "order_status": ["delivered", "delivered"],
        "delivered_on_time": [True, False],
        "delivery_days": [3.0, 9.0],
    })
    reviews = pd.DataFrame({
        "review_id": ["r1", "r2"],
        "order_id": ["a", "b"],
        "review_score": [5, 2],
    })
    result = review_summary(orders, reviews)
    assert result["average_score"] == 3.5
    assert result["reviews"] == 2
    assert set(result["by_delivery"]["delivery_group"]) == {"No prazo", "Atrasado"}
