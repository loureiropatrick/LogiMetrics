import streamlit as st
import plotly.express as px

from src.dashboard import filtered_orders, related_dataset
from src.metrics import review_summary

st.set_page_config(page_title="Experiência | LogiMetrics", page_icon="⭐", layout="wide")
st.title("⭐ Experiência do Cliente")
st.caption("Avaliações relacionadas à pontualidade das entregas.")
try:
    orders = filtered_orders()
    if orders.empty:
        st.info('Nenhum pedido neste recorte. Altere os filtros.')
        st.stop()
    result = review_summary(orders, related_dataset("reviews", orders))
    a, b = st.columns(2)
    a.metric("Nota média", f"{result['average_score']:.2f} / 5")
    b.metric("Avaliações analisadas", f"{result['reviews']:,}".replace(",", "."))
    left, right = st.columns(2)
    with left:
        st.subheader("Nota média por pontualidade")
        st.plotly_chart(px.bar(result["by_delivery"], x="delivery_group", y="average_score", text_auto=".2f",
                               labels={"delivery_group": "Entrega", "average_score": "Nota média"}),
                        use_container_width=True)
    with right:
        st.subheader("Distribuição das avaliações")
        st.plotly_chart(px.bar(result["distribution"], x="review_score", y="reviews",
                               labels={"review_score": "Nota", "reviews": "Avaliações"}),
                        use_container_width=True)
    st.dataframe(result["by_delivery"], use_container_width=True, hide_index=True)
except (FileNotFoundError, ValueError, KeyError) as exc:
    st.warning(f"Não foi possível montar a análise de experiência: {exc}")
