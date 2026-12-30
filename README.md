# Concessionária DB2 (Python)

Sistema de linha de comando para cadastro e consulta de veículos em **IBM DB2**, organizado em arquitetura em camadas.

## Estrutura do projeto

- `sql/01_create_tables.sql`: DDL da tabela `CONCESSIONARIA.VEICULOS` e índices.
- `src/config/database.py`: leitura de variáveis de ambiente (`Db2Config`) e gestão de ligação (`get_db2_connection`).
- `src/models/veiculo.py`: entidade de domínio `Veiculo` e validações de placa, chassi, ano, preço e status.
- `src/repositories/veiculo_repository.py`: acesso a dados via `ibm_db` com instruções parametrizadas e controlo de transação (`commit`/`rollback`).
- `src/services/veiculo_service.py`: regras de negócio (conversão de preço, bloqueio de placa duplicada e consultas).
- `src/main.py`: menu interativo CLI.
- `tests/test_veiculo_service.py`: testes unitários com `unittest` e `MagicMock`.

## Configuração de ambiente (`.env`)

1. Copie `.env.example` para `.env`: `Copy-Item .env.example .env`
2. Preencha `DB2_DATABASE`, `DB2_HOSTNAME`, `DB2_PORT`, `DB2_PROTOCOL`, `DB2_USERNAME`, `DB2_PASSWORD` e `DB2_SCHEMA` no `.env` (ignorado pelo Git).

## Base de dados

Execute `sql/01_create_tables.sql` no schema `CONCESSIONARIA` da instância IBM DB2 antes de iniciar o CLI.

## Testes unitários

Defina `$env:PYTHONPATH = "."` e execute `python -m unittest discover -s tests -t . -v`.

## Execução com IBM DB2

Requer ambiente Python com suporte ao driver `ibm_db` (CLI/driver compatível com a plataforma): crie e ative `.venv`, instale `requirements.txt` e execute `python -m src.main`.

------------>

$readme = @'
# Concessionária DB2 (Python)

Sistema de linha de comando (CLI) para cadastro e consulta de veículos utilizando **Python** e **IBM DB2**, estruturado em arquitetura em camadas com isolamento de dependências para testes unitários.

## Arquitetura e estrutura do projeto

```text
concessionaria-db2-python/
├── sql/
│   └── 01_create_tables.sql        # DDL da tabela CONCESSIONARIA.VEICULOS
├── src/
│   ├── config/
│   │   └── database.py             # Leitura do .env (Db2Config) e conexão (get_db2_connection)
│   ├── models/
│   │   └── veiculo.py              # Entidade Veiculo e validações de domínio
│   ├── repositories/
│   │   └── veiculo_repository.py   # Acesso a dados via ibm_db (commit/rollback)
│   ├── services/
│   │   └── veiculo_service.py      # Regras de negócio e orquestração
│   └── main.py                     # Menu interativo CLI
├── tests/
│   └── test_veiculo_service.py     # Testes unitários com unittest e MagicMock
├── .env.example                    # Modelo de variáveis de ambiente
├── .gitignore
├── requirements.txt
└── README.md
