"""Load Olist CSV files from the local data/raw directory."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
DATASETS = {
    "orders": "olist_orders_dataset.csv", "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv", "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv", "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv", "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

def load_dataset(dataset: str, data_dir: Path = RAW_DATA_DIR) -> pd.DataFrame:
    """Load one known Olist CSV, raising a helpful error when it is missing."""
    if dataset not in DATASETS:
        raise ValueError(f"Dataset desconhecido: {dataset}. Opções: {', '.join(DATASETS)}")
    path = data_dir / DATASETS[dataset]
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path.name}. Faça o download da base Olist e coloque o CSV em {data_dir}.")
    return pd.read_csv(path)

def load_orders(data_dir: Path = RAW_DATA_DIR) -> pd.DataFrame:
    """Load orders and derive delivery duration and on-time status."""
    orders = load_dataset("orders", data_dir)
    date_columns = ["order_purchase_timestamp", "order_approved_at", "order_delivered_carrier_date", "order_delivered_customer_date", "order_estimated_delivery_date"]
    for column in date_columns:
        if column in orders.columns:
            orders[column] = pd.to_datetime(orders[column], errors="coerce")
    if {"order_purchase_timestamp", "order_delivered_customer_date"}.issubset(orders.columns):
        orders["delivery_days"] = (orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]).dt.total_seconds() / 86400
    if {"order_delivered_customer_date", "order_estimated_delivery_date"}.issubset(orders.columns):
        delivered = orders["order_delivered_customer_date"].notna() & orders["order_estimated_delivery_date"].notna()
        orders["delivered_on_time"] = pd.Series(pd.NA, index=orders.index, dtype="boolean")
        # Olist's estimated delivery date represents a calendar day.
        orders.loc[delivered, "delivered_on_time"] = (
            orders.loc[delivered, "order_delivered_customer_date"].dt.normalize()
            <= orders.loc[delivered, "order_estimated_delivery_date"].dt.normalize()
        )
    return orders
