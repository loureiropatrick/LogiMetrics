"""LogiMetrics — Logistics Intelligence dashboard."""
import streamlit as st

from src.data_quality import data_readiness

st.set_page_config(page_title="LogiMetrics | Logistics Intelligence", page_icon="📦", layout="wide")
st.title("📦 LogiMetrics")
st.caption("Logistics Intelligence · Brazilian E-Commerce Public Dataset by Olist")

readiness = data_readiness()
if readiness["ready"]:
    st.success("Base de dados encontrada e com estrutura mínima validada.")
else:
    st.info("A base Olist ainda não está completa. Faça o download e coloque os arquivos CSV diretamente em `data/raw/`.")
    missing = readiness["missing_files"]
    if missing:
        st.markdown("**Arquivos ainda não encontrados:**")
        from src.data_loader import DATASETS
        for dataset in missing:
            st.write(f"- `{DATASETS[dataset]}`")
    if readiness["schema_errors"]:
        st.warning("Alguns arquivos foram encontrados, mas não possuem todas as colunas esperadas.")
        for dataset, columns in readiness["schema_errors"].items():
            st.write(f"- **{dataset}:** {', '.join(columns)}")

a, b, c = st.columns(3)
a.metric("Fonte de dados", "Olist")
b.metric("Aplicação", "Streamlit")
c.metric("Validação", "Concluída" if readiness["ready"] else "Aguardando CSVs")

st.markdown(
    "### O que será analisado\n"
    "- **Entregas:** pontualidade, atrasos e tempo entre compra e entrega.\n"
    "- **Fretes:** custos por pedido, estado e categoria.\n"
    "- **Experiência:** relação entre atraso e avaliação do cliente."
)
st.caption("Projeto de portfólio. Consulte a licença da base Olist antes de qualquer uso comercial.")
