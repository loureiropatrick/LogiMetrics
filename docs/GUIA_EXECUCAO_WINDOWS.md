# Guia de execução no Windows

Este guia prepara o ambiente local do LogiMetrics. O download da base Olist será feito separadamente pelo usuário.

## 1. Pré-requisitos

- Windows 10 ou 11
- Python 3.11 ou 3.12
- Git (opcional, caso prefira clonar o repositório)

Durante a instalação do Python, marque **Add Python to PATH**.

## 2. Baixar o projeto

Opção A — Git:

```powershell
git clone https://github.com/loureiropatrick/LogiMetrics.git
cd LogiMetrics
```

Opção B — sem Git:
1. Abra https://github.com/loureiropatrick/LogiMetrics
2. Clique em **Code** e depois em **Download ZIP**.
3. Extraia o ZIP.
4. Abra o PowerShell dentro da pasta extraída.

## 3. Criar o ambiente Python

No PowerShell, dentro da pasta LogiMetrics:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação do ambiente, execute apenas nesta janela:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Baixar e organizar a base Olist

Baixe o conjunto **Brazilian E-Commerce Public Dataset by Olist** no Kaggle:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Extraia o ZIP e copie os CSVs para a pasta `data/raw/` do projeto. Os arquivos esperados são:

- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_customers_dataset.csv`
- `olist_sellers_dataset.csv`
- `olist_products_dataset.csv`
- `olist_geolocation_dataset.csv`
- `product_category_name_translation.csv`

Não é necessário renomear os arquivos. **Não publique os CSVs no GitHub**: eles são ignorados pelo `.gitignore`.

## 5. Executar o dashboard

```powershell
streamlit run app.py
```

O Streamlit abrirá o dashboard no navegador. Para encerrar, volte ao PowerShell e pressione `Ctrl+C`.

## 6. Executar os testes

```powershell
pytest -q
```

## Solução rápida de problemas

- **'py' não é reconhecido:** reinstale o Python marcando a opção de adicionar ao PATH.
- **Não foi possível ativar .venv:** aplique a política de execução temporária indicada na etapa 3.
- **Arquivo CSV não encontrado:** confira se os arquivos estão diretamente em `data/raw/`, e não em uma subpasta criada ao extrair o ZIP.
- **'streamlit' não é reconhecido:** confirme que o ambiente `.venv` está ativado e execute novamente `pip install -r requirements.txt`.
