"""LogiMetrics — Logistics Intelligence dashboard."""
import streamlit as st

st.set_page_config(page_title="LogiMetrics | Logistics Intelligence", page_icon="📦", layout="wide")
st.title("📦 LogiMetrics")
st.caption("Logistics Intelligence · Brazilian E-Commerce Public Dataset by Olist")
st.info("Bem-vindo ao LogiMetrics. Adicione os arquivos CSV da Olist à pasta `data/raw/` para habilitar as análises.")
a, b, c = st.columns(3)
a.metric("Fonte de dados", "Olist")
b.metric("Aplicação", "Streamlit")
c.metric("Etapa atual", "Fundação")
st.markdown("### O que será analisado\n- **Entregas:** pontualidade, atrasos e tempo entre compra e entrega.\n- **Fretes:** custos por pedido, estado e categoria.\n- **Experiência:** relação entre atraso e avaliação do cliente.")
st.caption("Projeto de portfólio. Consulte a licença da base Olist antes de qualquer uso comercial.")
