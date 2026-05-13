# Sistema de Estoque CLI

> 🟡 Pleno — Controle de estoque com SQLite — entradas, saídas e categorias

## Diagrama

```mermaid
flowchart TD
    A([Menu]) --> B{Opção}
    B -->|Listar| C[SELECT produtos]
    B -->|Adicionar| D[INSERT produto]
    B -->|Entrada| E[UPDATE qty + N]
    B -->|Saída| F{qty suficiente?}
    F -->|Não| G[Erro]
    F -->|Sim| H[UPDATE qty - N]
    C & D & E & H --> I[(estoque.db)]
```

## Tecnologias

- Python 3.11+
- SQLite (stdlib)
- tabulate

## Como usar

```bash
pip install -r requirements.txt
python main.py
```

## Estrutura

```
estoque-cli-py/
├── main.py
├── database.py
└── requirements.txt
```
