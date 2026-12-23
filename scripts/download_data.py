"""Download and extract the public Olist CSV mirrors into data/raw.

The mirror contains gzip-compressed copies of the Olist dataset. The original
source and licence remain Olist / Kaggle (CC BY-NC-SA 4.0).
"""
from __future__ import annotations

import gzip
import shutil
import urllib.error
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
FILES = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_geolocation_dataset.csv",
    "product_category_name_translation.csv",
]
MIRRORS = [
    "https://raw.githubusercontent.com/infobarbosa/dataset-olist/main/data/",
    "https://raw.githubusercontent.com/labzinho/dataset-olist/main/data/",
]


def download_file(filename: str, destination: Path) -> None:
    """Download one gzip file from the educational mirror and extract its CSV."""
    errors = []
    for base_url in MIRRORS:
        url = base_url + filename + ".gz"
        compressed = destination.with_suffix(destination.suffix + ".gz")
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "LogiMetrics-data-loader/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response, compressed.open("wb") as output:
                shutil.copyfileobj(response, output)
            with gzip.open(compressed, "rb") as source, destination.open("wb") as output:
                shutil.copyfileobj(source, output)
            compressed.unlink(missing_ok=True)
            print(f"OK  {filename}")
            return
        except (OSError, urllib.error.URLError, gzip.BadGzipFile) as exc:
            errors.append(f"{url}: {exc}")
            compressed.unlink(missing_ok=True)
            destination.unlink(missing_ok=True)
    raise RuntimeError("Não foi possível baixar " + filename + "\n" + "\n".join(errors))


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print("Baixando a base Olist para:", RAW_DIR)
    for filename in FILES:
        target = RAW_DIR / filename
        if target.exists() and target.stat().st_size > 0:
            print(f"PULADO (já existe): {filename}")
            continue
        download_file(filename, target)
    print("\nDownload concluído. Confira a licença CC BY-NC-SA 4.0 antes de redistribuir ou usar comercialmente.")


if __name__ == "__main__":
    main()
