# LogiMetrics — Logistics Intelligence

Dashboard de inteligência logística desenvolvido em Python, Pandas, Plotly e Streamlit com o **Brazilian E-Commerce Public Dataset by Olist**.

> Projeto de portfólio e estudo. A base reúne aproximadamente 100 mil pedidos históricos realizados entre 2016 e 2018; portanto, não representa necessariamente a operação atual do comércio eletrônico brasileiro.

## Como entender o painel

A página inicial reúne os principais números e explica o que eles significam. Use os filtros de ano e estado do cliente na barra lateral para explorar um grupo de pedidos. Os filtros também se aplicam às páginas de Entregas, Fretes e Experiência.

- **Entregues no prazo** mostra a parcela das entregas recebidas até o dia previsto. Pedidos sem as datas necessárias ficam fora desse cálculo.
- **Tempo médio de entrega** indica quantos dias se passaram entre a compra e o recebimento.
- **Frete médio** é o valor médio de frete por pedido com itens registrados.
- Os gráficos mostram a evolução dos pedidos, seus status, os estados com mais compras e as notas dos clientes.

Os dados são históricos. Use o painel para explorar os padrões da base Olist.
## Funcionalidades

### 🚚 Entregas
- Volume total e pedidos entregues.
- Percentual de entregas realizadas até a data estimada.
- Tempo médio entre compra e entrega.
- Pedidos atrasados.
- Evolução mensal e distribuição por status.

### 💰 Fretes
- Valor total de frete.
- Frete médio por pedido.
- Participação do frete sobre o valor dos itens.
- Distribuição dos valores e análise por estado do cliente.

### ⭐ Experiência do cliente
- Nota média das avaliações.
- Distribuição das notas.
- Comparação da avaliação média entre pedidos entregues no prazo e atrasados.

## Tecnologias

Python 3.11+ · Pandas · NumPy · Streamlit · Plotly · Pytest

## Estrutura do projeto

```text
LogiMetrics/
├── app.py
├── requirements.txt
├── README.md
├── docs/
│   └── GUIA_EXECUCAO_WINDOWS.md
├── scripts/
│   └── download_data.py
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── data_loader.py
│   ├── data_quality.py
│   └── metrics.py
├── pages/
│   ├── 1_Entregas.py
│   ├── 2_Fretes.py
│   └── 3_Experiencia.py
└── tests/
```

## Instalação e execução

1. Crie um ambiente virtual: `python -m venv .venv`.
2. Ative o ambiente virtual.
3. Instale as dependências: `pip install -r requirements.txt`.
4. Baixe os dados com o script: `python scripts/download_data.py`.
5. Inicie o dashboard: `streamlit run app.py`.
6. Execute os testes: `pytest -q`.

O passo a passo específico para Windows está em [docs/GUIA_EXECUCAO_WINDOWS.md](docs/GUIA_EXECUCAO_WINDOWS.md).

## Fonte dos dados, atribuição e licença

**Fonte original:** Olist, [Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), publicado no Kaggle.

A base original é disponibilizada sob a licença **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. Este projeto mantém a atribuição à Olist. A cópia comprimida usada pelo script de download é um espelho educacional de arquivos do conjunto original; não possui vínculo com a Olist.

- Atribuição: Olist — Brazilian E-Commerce Public Dataset.
- Uso não comercial: a licença não autoriza uso comercial sem outra permissão.
- Compartilhamento pela mesma licença: redistribuições devem respeitar a licença original.

Os arquivos CSV são baixados para a máquina local e não são versionados neste repositório.

## Qualidade e limitações

- O dashboard verifica a presença dos arquivos e colunas essenciais antes das análises.
- Os dados são históricos (2016–2018), anonimizados e não devem ser tratados como retrato do mercado atual.
- A pontualidade é calculada comparando a data efetiva de entrega com a data estimada registrada no pedido.
- O tempo de entrega considera a diferença entre a compra e a entrega ao cliente.
- A base não permite uma avaliação confiável de transportadoras individuais.
- A análise por estado usa o estado do cliente, não necessariamente o estado de origem do vendedor.
- Pedidos sem data de entrega ou sem data estimada não entram no cálculo de pontualidade.

## Autor

[ loureiropatrick ](https://github.com/loureiropatrick)
