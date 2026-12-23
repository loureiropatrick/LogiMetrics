# LogiMetrics — Logistics Intelligence

Dashboard de análise logística desenvolvido em Python e Streamlit com o **Brazilian E-Commerce Public Dataset by Olist**.

> Projeto de portfólio e estudo. A base contém dados históricos de pedidos de e-commerce brasileiro, referentes ao período de 2016 a 2018. Não representa necessariamente a operação atual do mercado.

## Objetivos
- Medir desempenho das entregas e pontualidade.
- Analisar custos de frete por pedido e região.
- Investigar a relação entre atrasos e avaliações dos clientes.
- Transformar dados operacionais em indicadores para tomada de decisão.

## Tecnologias
Python · Pandas · NumPy · Streamlit · Plotly · Pytest

## Estrutura
```text
logimetrics/
├── app.py
├── requirements.txt
├── README.md
├── data/{raw,processed}/
├── src/{data_loader.py,metrics.py}
├── pages/{1_Entregas.py,2_Fretes.py,3_Experiencia.py}
└── tests/test_metrics.py
```

## Como executar
1. Crie e ative um ambiente virtual: `python -m venv .venv`.
2. Instale dependências: `pip install -r requirements.txt`.
3. Baixe o dataset no Kaggle e extraia os CSVs para `data/raw/`.
4. Execute: `streamlit run app.py`.
5. Teste: `pytest -q`.

## Dataset e licença
Fonte: [Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/olistbr/brazilian-ecommerce).

A página do dataset informa licença **CC BY-NC-SA 4.0**. Dê os créditos apropriados, consulte os termos completos e respeite as restrições de uso não comercial e compartilhamento pela mesma licença. Os arquivos de dados não são incluídos neste repositório.

## Escopo e limitações
- A base é histórica (2016–2018).
- Não há identificação confiável de transportadoras individuais para comparação de desempenho por transportadora.
- Métricas de entrega consideram pedidos entregues e datas válidas.
- O projeto está em desenvolvimento incremental.

## Roadmap
- [x] Estrutura inicial e leitura dos CSVs
- [x] Primeiros indicadores de entrega
- [ ] Análise exploratória e qualidade dos dados
- [ ] Indicadores de frete e geografia
- [ ] Relação entre prazo e satisfação
- [ ] Dashboard interativo com filtros e gráficos
- [ ] Testes ampliados e publicação

## Autor
[loureiropatrick](https://github.com/loureiropatrick)
