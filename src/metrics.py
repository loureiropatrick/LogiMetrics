"""Business metrics for the LogiMetrics dashboard."""
import pandas as pd

def delivery_kpis(orders: pd.DataFrame) -> dict:
    """Calculate core delivery KPIs using delivered orders only."""
    required = {"order_status", "delivery_days", "delivered_on_time"}
    missing = required.difference(orders.columns)
    if missing:
        raise ValueError(f"Colunas necessárias ausentes: {', '.join(sorted(missing))}")
    delivered = orders.loc[orders["order_status"].eq("delivered")].copy()
    durations = delivered["delivery_days"].dropna()
    punctuality = delivered["delivered_on_time"].dropna()
    return {
        "total_orders": int(len(orders)), "delivered_orders": int(len(delivered)),
        "on_time_rate": float(punctuality.astype(bool).mean() * 100) if len(punctuality) else 0.0,
        "average_delivery_days": float(durations.mean()) if len(durations) else 0.0,
        "late_orders": int((~punctuality.astype(bool)).sum()) if len(punctuality) else 0,
    }

def monthly_orders(orders: pd.DataFrame) -> pd.DataFrame:
    """Return monthly order volume based on purchase timestamp."""
    if "order_purchase_timestamp" not in orders.columns:
        raise ValueError("Coluna order_purchase_timestamp não encontrada.")
    frame = orders.dropna(subset=["order_purchase_timestamp"]).copy()
    frame["month"] = frame["order_purchase_timestamp"].dt.to_period("M").dt.to_timestamp()
    return frame.groupby("month", as_index=False).agg(orders=("order_id", "nunique"))
