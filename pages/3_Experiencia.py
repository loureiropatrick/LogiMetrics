import streamlit as st
from src.data_loader import load_dataset
st.set_page_config(page_title="Experiência | LogiMetrics", page_icon="⭐", layout="wide")
st.title("⭐ Experiência do Cliente")
st.write("Próxima entrega: relação entre prazo de entrega, atrasos e avaliações.")
try:
    reviews = load_dataset("reviews")
    st.metric("Avaliações disponíveis", f"{len(reviews):,}".replace(",", "."))
    st.dataframe(reviews.head(20), use_container_width=True)
except FileNotFoundError as exc:
    st.info(str(exc))
