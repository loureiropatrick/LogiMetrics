import streamlit as st
import plotly.express as px

from src.dashboard import filtered_orders, related_dataset, get_dataset
from src.metrics import freight_summary, freight_by_state

st.set_page_config(page_title="Fretes | LogiMetrics", page_icon="💰", layout="wide")
st.title("💰 Análise de Fretes")
st.caption("Custos observados nos itens dos pedidos.")
try:
    orders = filtered_orders()
    if orders.empty:
        st.info('Nenhum pedido neste recorte. Altere os filtros.')
        st.stop()
    items = related_dataset("order_items", orders)
    summary = freight_summary(items)
    money = lambda value: f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    a, b, c = st.columns(3)
    a.metric("Frete total", money(summary["total_freight"]))
    b.metric("Frete médio por pedido", money(summary["average_freight_per_order"]))
    c.metric("Frete / valor dos itens", f"{summary['freight_share_pct']:.1f}%")
    st.subheader("Distribuição do frete por pedido")
    st.plotly_chart(px.histogram(summary["orders"], x="freight_value", nbins=40,
                                 labels={"freight_value": "Frete por pedido (R$)", "count": "Pedidos"}),
                    use_container_width=True)
    customers = get_dataset("customers")
    by_state = freight_by_state(items, orders, customers)
    st.subheader("Frete total por estado do cliente")
    st.plotly_chart(px.bar(by_state, x="customer_state", y="freight_value",
                           labels={"customer_state": "Estado", "freight_value": "Frete total (R$)"}),
                    use_container_width=True)
    st.dataframe(by_state, use_container_width=True, hide_index=True)
except (FileNotFoundError, ValueError, KeyError) as exc:
    st.warning(f"Não foi possível montar a análise de fretes: {exc}")
