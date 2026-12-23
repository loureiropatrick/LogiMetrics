"""Visão geral do LogiMetrics."""
import plotly.express as px
import streamlit as st

from src.dashboard import filtered_orders, related_dataset, number, money, section
from src.data_quality import data_readiness
from src.metrics import delivery_kpis, freight_summary, monthly_orders, review_summary

st.set_page_config(page_title="LogiMetrics | Visão geral", page_icon="📦", layout="wide")
st.markdown("""<style>
.block-container {padding-top: 2rem; max-width: 1450px}
[data-testid="stMetric"] {background: #14283f; border: 1px solid #29425e; border-radius: 14px; padding: 16px}
[data-testid="stMetric"] label, [data-testid="stMetricValue"] {color: #f4f8ff}
.hero {background: linear-gradient(110deg,#10243a,#145e70); padding: 26px 30px; border-radius: 18px; color: white; margin-bottom: 22px}
.hero h1 {margin: 0; color: white; font-size: 2.4rem}
.hero p {margin: 8px 0 0; color: #d8edf1}
</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><div style="font-size:0.8rem;letter-spacing:0.12em">INTELIGÊNCIA LOGÍSTICA</div><h1>📦 LogiMetrics</h1><p>Entenda como os pedidos chegam aos clientes, quanto custa o frete e como os compradores avaliam a entrega.</p></div>', unsafe_allow_html=True)
readiness = data_readiness()
if not readiness["ready"]:
    st.info("Para começar, baixe a base Olist com o comando abaixo na pasta do projeto.")
    st.code("python scripts/download_data.py")
    if readiness["missing_files"]:
        st.write("Arquivos pendentes:", ", ".join(readiness["missing_files"]))
    if readiness["schema_errors"]:
        st.write("Colunas ausentes:", readiness["schema_errors"])
    st.stop()

orders = filtered_orders()
if orders.empty:
    st.info("Nenhum pedido corresponde aos filtros. Selecione outro ano ou estado na barra lateral.")
    st.stop()
kpi = delivery_kpis(orders)
items = related_dataset("order_items", orders)
reviews = related_dataset("reviews", orders)
freight = freight_summary(items)
rating = review_summary(orders, reviews)
section("Resumo da operação", "Os números abaixo acompanham os filtros da barra lateral.")
a, b, c, d = st.columns(4)
a.metric("Pedidos registrados", number(kpi["total_orders"]), help="Todos os pedidos no período e estado selecionados.")
b.metric("Entregues no prazo", f'{number(kpi["on_time_rate"], 1)}%' if kpi["delivered_orders"] else "—", help="Percentual entre entregas com datas disponíveis para comparação.")
c.metric("Tempo médio de entrega", f'{number(kpi["average_delivery_days"], 1)} dias' if kpi["delivered_orders"] else "—", help="Tempo entre a compra e a entrega ao cliente.")
d.metric("Frete médio por pedido", money(freight["average_freight_per_order"]) if len(items) else "—", help="Média do frete dos pedidos com itens registrados.")
st.markdown("#### O que esses números dizem")
st.write(f'De {number(kpi["total_orders"])} pedidos, {number(kpi["delivered_orders"])} foram entregues. Em {number(kpi["late_orders"])} entregas, o cliente recebeu o pedido depois do dia previsto.')
if rating["reviews"]:
    st.write(f'Os pedidos entregues receberam nota média de {number(rating["average_score"], 1)} de 5 em {number(rating["reviews"])} avaliações.')
left, right = st.columns([3, 2])
with left:
    section("Pedidos ao longo do tempo", "Cada ponto mostra quantos pedidos foram feitos naquele mês.")
    trend = monthly_orders(orders)
    st.plotly_chart(px.line(trend, x="month", y="orders", markers=True, labels={"month":"Mês", "orders":"Pedidos"}, template="plotly_white"), use_container_width=True)
with right:
    section("Situação dos pedidos", "Veja quantos pedidos estão em cada etapa.")
    status = orders["order_status"].map({"delivered":"Entregue","canceled":"Cancelado","shipped":"Enviado","processing":"Em processamento","unavailable":"Indisponível","invoiced":"Faturado","created":"Criado","approved":"Aprovado"}).fillna("Outro").value_counts().rename_axis("Situação").reset_index(name="Pedidos")
    st.plotly_chart(px.pie(status, names="Situação", values="Pedidos", hole=.55, template="plotly_white"), use_container_width=True)
left, right = st.columns(2)
with left:
    section("Onde estão os pedidos?", "Estados dos clientes com maior volume de compras.")
    states = orders.groupby("customer_state").size().nlargest(10).rename_axis("Estado").reset_index(name="Pedidos")
    st.plotly_chart(px.bar(states, x="Estado", y="Pedidos", template="plotly_white"), use_container_width=True)
with right:
    section("Como os clientes avaliaram?", "Notas de 1 a 5 para pedidos entregues com avaliação.")
    if not rating["distribution"].empty:
        st.plotly_chart(px.bar(rating["distribution"], x="review_score", y="reviews", labels={"review_score":"Nota", "reviews":"Avaliações"}, template="plotly_white"), use_container_width=True)
    else:
        st.info("Sem avaliações para este recorte.")
st.caption("Fonte: Olist, pedidos históricos de 2016 a 2018. Os resultados descrevem a base histórica e podem diferir da operação atual.")
