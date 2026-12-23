import pandas as pd
from src.metrics import delivery_kpis, monthly_orders

def test_delivery_kpis_uses_delivered_orders_for_delivery_metrics():
    orders = pd.DataFrame({"order_id": ["a", "b", "c"], "order_status": ["delivered", "delivered", "canceled"], "delivery_days": [5.0, 8.0, float("nan")], "delivered_on_time": [True, False, pd.NA]})
    result = delivery_kpis(orders)
    assert result["total_orders"] == 3
    assert result["delivered_orders"] == 2
    assert result["on_time_rate"] == 50.0
    assert result["average_delivery_days"] == 6.5
    assert result["late_orders"] == 1

def test_monthly_orders_groups_by_purchase_month():
    orders = pd.DataFrame({"order_id": ["a", "b", "c"], "order_purchase_timestamp": pd.to_datetime(["2017-01-02", "2017-01-15", "2017-02-01"])})
    assert monthly_orders(orders)["orders"].tolist() == [2, 1]
