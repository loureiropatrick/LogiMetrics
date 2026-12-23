from pathlib import Path

import pandas as pd
import pytest

from src.data_quality import check_data_files, data_readiness, validate_columns


def test_check_data_files_reports_missing_csvs(tmp_path: Path):
    status = check_data_files(tmp_path)
    assert status["orders"] is False
    assert status["reviews"] is False


def test_validate_columns_returns_missing_fields():
    frame = pd.DataFrame(columns=["order_id", "order_status"])
    missing = validate_columns("orders", frame)
    assert "customer_id" in missing
    assert "order_purchase_timestamp" in missing


def test_validate_columns_rejects_unknown_dataset():
    with pytest.raises(ValueError):
        validate_columns("unknown", pd.DataFrame())


def test_data_readiness_is_false_when_files_are_missing(tmp_path: Path):
    result = data_readiness(tmp_path)
    assert result["ready"] is False
    assert "orders" in result["missing_files"]
