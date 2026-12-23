"""Business metrics for the LogiMetrics dashboard."""
import pandas as pd


def delivery_kpis(orders: pd.DataFrame) -> dict:
    required = {"order_status", "delivery_days", "delivered_on_time"}
    missing = required.difference(orders.columns)
    if missing:
        raise ValueError(f"Colunas necessárias ausentes: {', '.join(sorted(missing))}")
    delivered = orders.loc[orders["order_status"].eq("delivered")].copy()
    durations = delivered["delivery_days"].dropna()
    punctuality = delivered["delivered_on_time"].dropna().astype(bool)
    return {
        "total_orders": int(len(orders)),
        "delivered_orders": int(len(delivered)),
        "on_time_rate": float(punctuality.mean() * 100) if len(punctuality) else 0.0,
        "average_delivery_days": float(durations.mean()) if len(durations) else 0.0,
        "late_orders": int((~punctuality).sum()) if len(punctuality) else 0,
    }


def monthly_orders(orders: pd.DataFrame) -> pd.DataFrame:
    if "order_purchase_timestamp" not in orders.columns:
        raise ValueError("Coluna order_purchase_timestamp não encontrada.")
    frame = orders.dropna(subset=["order_purchase_timestamp"]).copy()
    frame["month"] = frame["order_purchase_timestamp"].dt.to_period("M").dt.to_timestamp()
    return frame.groupby("month", as_index=False).agg(orders=("order_id", "nunique"))


def freight_summary(items: pd.DataFrame) -> dict:
    required = {"order_id", "price", "freight_value"}
    missing = required.difference(items.columns)
    if missing:
        raise ValueError(f"Colunas necessárias ausentes: {', '.join(sorted(missing))}")
    total_freight = float(items["freight_value"].fillna(0).sum())
    total_price = float(items["price"].fillna(0).sum())
    per_order = items.groupby("order_id", as_index=False).agg(
        freight_value=("freight_value", "sum"), order_value=("price", "sum")
    )
    return {
        "total_freight": total_freight,
        "average_freight_per_order": float(per_order["freight_value"].mean()) if len(per_order) else 0.0,
        "freight_share_pct": total_freight / total_price * 100 if total_price else 0.0,
        "orders": per_order,
    }


def freight_by_state(items: pd.DataFrame, orders: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    order_customers = orders[["order_id", "customer_id"]].drop_duplicates("order_id")
    merged = items.merge(order_customers, on="order_id", how="left")
    merged = merged.merge(customers[["customer_id", "customer_state"]], on="customer_id", how="left")
    return merged.groupby("customer_state", as_index=False).agg(
        freight_value=("freight_value", "sum"), orders=("order_id", "nunique")
    ).sort_values("freight_value", ascending=False)


def review_summary(orders: pd.DataFrame, reviews: pd.DataFrame) -> dict:
    merged = reviews.merge(
        orders[["order_id", "order_status", "delivered_on_time", "delivery_days"]],
        on="order_id", how="inner",
    )
    merged = merged.loc[merged["order_status"].eq("delivered")].copy()
    merged["delivery_group"] = merged["delivered_on_time"].astype(object).map(
        {True: "No prazo", False: "Atrasado"}
    ).fillna("Sem informação")
    by_group = merged.groupby("delivery_group", as_index=False).agg(
        average_score=("review_score", "mean"), reviews=("review_id", "count")
    )
    return {
        "average_score": float(merged["review_score"].mean()) if len(merged) else 0.0,
        "reviews": int(len(merged)),
        "by_delivery": by_group,
        "distribution": merged.groupby("review_score", as_index=False).agg(
            reviews=("review_id", "count")
        ),
    }
