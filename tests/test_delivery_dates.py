import pandas as pd

from src.data_loader import load_orders
from src.metrics import delivery_kpis


def test_delivery_uses_calendar_day_and_ignores_missing_estimates(tmp_path):
    pd.DataFrame({
        "order_id": ["a", "b", "c", "d"],
        "order_status": ["delivered"] * 4,
        "order_purchase_timestamp": ["2018-01-01"] * 4,
        "order_delivered_customer_date": [
            "2018-01-05 18:00:00", "2018-01-06 09:00:00", "2018-01-05", None
        ],
        "order_estimated_delivery_date": ["2018-01-05", "2018-01-05", None, "2018-01-05"],
    }).to_csv(tmp_path / "olist_orders_dataset.csv", index=False)
    orders = load_orders(tmp_path)
    assert bool(orders.loc[0, "delivered_on_time"])
    assert not bool(orders.loc[1, "delivered_on_time"])
    assert pd.isna(orders.loc[2, "delivered_on_time"])
    assert pd.isna(orders.loc[3, "delivered_on_time"])
    assert delivery_kpis(orders)["on_time_rate"] == 50
