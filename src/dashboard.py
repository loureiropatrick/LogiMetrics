"""Shared dashboard data, filters and presentation helpers."""
import pandas as pd
import streamlit as st

from src.data_loader import DATASETS, RAW_DATA_DIR, load_dataset, load_orders


@st.cache_data(show_spinner=False)
def _cached_dataset(name: str, modified: int) -> pd.DataFrame:
    return load_orders() if name == "orders" else load_dataset(name)


def get_dataset(name: str) -> pd.DataFrame:
    """Invalidate the cache when the source CSV changes."""
    path = RAW_DATA_DIR / DATASETS[name]
    return _cached_dataset(name, path.stat().st_mtime_ns)


def _remember(widget: str, target: str) -> None:
    st.session_state[target] = st.session_state[widget]


def filtered_orders() -> pd.DataFrame:
    orders = get_dataset("orders")
    customers = get_dataset("customers")[["customer_id", "customer_state"]].drop_duplicates("customer_id")
    orders = orders.merge(customers, on="customer_id", how="left", validate="many_to_one")
    years = sorted(orders["order_purchase_timestamp"].dt.year.dropna().astype(int).unique().tolist())
    states = sorted(orders["customer_state"].dropna().unique().tolist())
    st.sidebar.header("Filtros da análise")
    selected_year = st.session_state.get("analysis_year", "Todos")
    selected_state = st.session_state.get("analysis_state", "Todos")
    year_options = ["Todos", *years]
    state_options = ["Todos", *states]
    st.sidebar.selectbox("Ano da compra", year_options,
                         index=year_options.index(selected_year) if selected_year in year_options else 0,
                         key="_year_widget", on_change=_remember, args=("_year_widget", "analysis_year"))
    st.sidebar.selectbox("Estado do cliente", state_options,
                         index=state_options.index(selected_state) if selected_state in state_options else 0,
                         key="_state_widget", on_change=_remember, args=("_state_widget", "analysis_state"))
    if selected_year != "Todos":
        orders = orders.loc[orders["order_purchase_timestamp"].dt.year.eq(selected_year)]
    if selected_state != "Todos":
        orders = orders.loc[orders["customer_state"].eq(selected_state)]
    st.sidebar.caption(f"{len(orders):,} pedidos no recorte".replace(",", "."))
    return orders


def related_dataset(name: str, orders: pd.DataFrame) -> pd.DataFrame:
    frame = get_dataset(name)
    return frame.loc[frame["order_id"].isin(orders["order_id"])].copy()


def number(value: float, decimals: int = 0) -> str:
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def money(value: float) -> str:
    return f"R$ {number(value, 2)}"


def section(title: str, subtitle: str) -> None:
    st.subheader(title)
    st.caption(subtitle)
