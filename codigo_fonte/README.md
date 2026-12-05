# Aplicação Livraria (NoSQL - MongoDB)

Esta é uma aplicação de gerenciamento de livraria desenvolvida em Python.
Possui interface gráfica (GUI) usando `customtkinter` e acesso a banco de dados NoSQL **MongoDB** via `pymongo`.

## Pré-requisitos

1. **Python 3.10+** instalado.
2. **MongoDB Community Server** instalado e rodando (padrão: `localhost:27017`).

## Configuração do Banco de Dados

Abra o arquivo `database.py` e configure a URI de conexão do seu servidor MongoDB:

```python
DB_CONFIG = {
    'uri': 'mongodb://localhost:27017/',
    'dbname': 'livraria_db'
}
```

## Instalação das Dependências

Abra o terminal na pasta `codigo_fonte` e execute:

```bash
pip install -r requirements.txt
```

## Importar Dados de Exemplo (Opcional)

Para importar os dados convertidos do backup para o MongoDB, execute dentro de `codigo_fonte`:

```bash
python seed_mongodb.py
```

## Como Executar

Para rodar a aplicação com Interface Gráfica, execute:

```bash
python app.py
```
