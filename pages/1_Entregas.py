import streamlit as st
import plotly.express as px

from src.dashboard import filtered_orders
from src.metrics import delivery_kpis, monthly_orders

st.set_page_config(page_title="Entregas | LogiMetrics", page_icon="🚚", layout="wide")
st.title("🚚 Performance de Entregas")
st.caption("Indicadores calculados a partir dos pedidos registrados na base Olist.")
try:
    orders = filtered_orders()
    if orders.empty:
        st.info('Nenhum pedido neste recorte. Altere os filtros.')
        st.stop()
    kpis = delivery_kpis(orders)
    a, b, c, d, e = st.columns(5)
    a.metric("Pedidos", f"{kpis['total_orders']:,}".replace(",", "."))
    b.metric("Entregues", f"{kpis['delivered_orders']:,}".replace(",", "."))
    c.metric("No prazo", f"{kpis['on_time_rate']:.1f}%")
    d.metric("Tempo médio", f"{kpis['average_delivery_days']:.1f} dias")
    e.metric("Atrasados", f"{kpis['late_orders']:,}".replace(",", "."))
    left, right = st.columns(2)
    with left:
        st.subheader("Volume mensal de pedidos")
        st.plotly_chart(px.line(monthly_orders(orders), x="month", y="orders", markers=True,
                                labels={"month": "Mês", "orders": "Pedidos"}), use_container_width=True)
    with right:
        st.subheader("Situação dos pedidos")
        status = orders["order_status"].value_counts().rename_axis("status").reset_index(name="orders")
        st.plotly_chart(px.bar(status, x="status", y="orders",
                               labels={"status": "Status", "orders": "Pedidos"}), use_container_width=True)
    st.subheader("Amostra de pedidos")
    st.dataframe(orders.head(100), use_container_width=True, hide_index=True)
except (FileNotFoundError, ValueError) as exc:
    st.warning(str(exc))
