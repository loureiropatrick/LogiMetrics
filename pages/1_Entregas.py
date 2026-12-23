import streamlit as st
from src.data_loader import load_orders
from src.metrics import delivery_kpis
st.set_page_config(page_title="Entregas | LogiMetrics", page_icon="🚚", layout="wide")
st.title("🚚 Performance de Entregas")
try:
    kpis = delivery_kpis(load_orders())
    a, b, c, d = st.columns(4)
    a.metric("Pedidos", f"{kpis['total_orders']:,}".replace(",", "."))
    b.metric("Entregues", f"{kpis['delivered_orders']:,}".replace(",", "."))
    c.metric("Entregas no prazo", f"{kpis['on_time_rate']:.1f}%")
    d.metric("Tempo médio", f"{kpis['average_delivery_days']:.1f} dias")
except (FileNotFoundError, ValueError) as exc:
    st.warning(str(exc))
