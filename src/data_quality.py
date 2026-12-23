"""Data quality checks for the Olist source files."""
from pathlib import Path

import pandas as pd

from src.data_loader import DATASETS, RAW_DATA_DIR

REQUIRED_COLUMNS = {
    "orders": {
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    },
    "order_items": {"order_id", "order_item_id", "product_id", "seller_id", "price", "freight_value"},
    "payments": {"order_id", "payment_type", "payment_value"},
    "reviews": {"review_id", "order_id", "review_score"},
    "customers": {"customer_id", "customer_state"},
}


def check_data_files(data_dir: Path = RAW_DATA_DIR) -> dict:
    """Return the availability of each expected CSV without loading its contents."""
    return {
        dataset: (data_dir / filename).is_file()
        for dataset, filename in DATASETS.items()
    }


def validate_columns(dataset: str, frame: pd.DataFrame) -> list[str]:
    """Return missing required columns for a dataset; unknown datasets are rejected."""
    if dataset not in REQUIRED_COLUMNS:
        raise ValueError(
            f"Não há regras de validação definidas para: {dataset}."
        )
    return sorted(REQUIRED_COLUMNS[dataset].difference(frame.columns))


def data_readiness(data_dir: Path = RAW_DATA_DIR) -> dict:
    """Summarize whether the minimum files and schemas needed for analysis are ready."""
    files = check_data_files(data_dir)
    missing_files = [name for name, exists in files.items() if not exists]
    schema_errors = {}

    for dataset in REQUIRED_COLUMNS:
        if not files.get(dataset, False):
            continue
        frame = pd.read_csv(data_dir / DATASETS[dataset], nrows=5)
        missing_columns = validate_columns(dataset, frame)
        if missing_columns:
            schema_errors[dataset] = missing_columns

    return {
        "files": files,
        "missing_files": missing_files,
        "schema_errors": schema_errors,
        "ready": not missing_files and not schema_errors,
    }
