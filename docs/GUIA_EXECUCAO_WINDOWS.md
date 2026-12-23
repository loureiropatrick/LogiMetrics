# Guia de execução no Windows

Este guia prepara o ambiente local do LogiMetrics. O projeto baixa automaticamente os arquivos da base Olist por meio de um script; você não precisa baixar cada CSV manualmente.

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

Se o PowerShell bloquear a ativação do ambiente, execute nesta janela:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Baixar automaticamente a base Olist

Com o ambiente virtual ativado, execute:

```powershell
python scripts/download_data.py
```

O script baixa e extrai os nove CSVs para `data/raw/`. A origem original é o conjunto da Olist publicado no Kaggle; o script usa um espelho público educacional dos arquivos comprimidos. É necessária conexão com a internet.

Se o espelho estiver indisponível, baixe a base original em https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce, extraia os arquivos e coloque os nove CSVs diretamente em `data/raw/`.

**Importante:** a base é licenciada em CC BY-NC-SA 4.0. Respeite a atribuição, a restrição de uso não comercial e as condições de compartilhamento pela mesma licença. Os CSVs não são enviados ao GitHub.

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
- **Falha no download:** confira a conexão. Se o espelho estiver indisponível, use o link oficial do Kaggle e copie os CSVs para `data/raw/`.
- **'streamlit' não é reconhecido:** confirme que o ambiente `.venv` está ativado e execute novamente `pip install -r requirements.txt`.
