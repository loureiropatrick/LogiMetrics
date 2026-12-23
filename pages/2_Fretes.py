import streamlit as st
from src.data_loader import load_dataset
st.set_page_config(page_title="Fretes | LogiMetrics", page_icon="💰", layout="wide")
st.title("💰 Análise de Fretes")
st.write("Próxima entrega: indicadores de frete por pedido, estado e categoria.")
try:
    items = load_dataset("order_items")
    st.metric("Registros de itens de pedidos", f"{len(items):,}".replace(",", "."))
    st.dataframe(items.head(20), use_container_width=True)
except FileNotFoundError as exc:
    st.info(str(exc))
