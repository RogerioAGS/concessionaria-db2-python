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

O concessionaria-db2-python funciona como uma aplicação CLI em Python estruturada em camadas para cadastrar e consultar veículos sobre uma base IBM DB2, separando regras de domínio, acesso a dados e configuração de ambiente.

Fluxo de funcionamento
Entrada e interface (src/main.py)
Expõe o menu interativo de linha de comando e recebe as ações do utilizador (cadastro, consulta por filtros e busca por placa), delegando a execução para a camada de serviço.

Regras de negócio (src/services/veiculo_service.py)
Coordena as operações antes de persistir ou ler dados: converte e valida valores (como o preço), impede duplicidade de placa e aplica filtros de consulta (marca e status).

Modelo de domínio (src/models/veiculo.py)
Representa a entidade Veiculo e concentra as validações intrínsecas do registo (normalização textual, formato de placa e chassi, faixa de ano, preço positivo e estados permitidos).

Persistência e transações (src/repositories/veiculo_repository.py)
Executa instruções parametrizadas via ibm_db contra CONCESSIONARIA.VEICULOS, aplicando commit quando a operação conclui e rollback em falhas para manter a integridade transacional.

Configuração e esquema (src/config/database.py, sql/01_create_tables.sql, .env)
Lê as variáveis de conexão (DB2_DATABASE, DB2_HOSTNAME, DB2_PORT, DB2_PROTOCOL, DB2_USERNAME, DB2_PASSWORD, DB2_SCHEMA) a partir do .env via python-dotenv e abre a ligação com o DB2.

Isolamento para testes e execução
Testes unitários (tests/test_veiculo_service.py): usam unittest e MagicMock (com isolamento de ibm_db via sys.modules), permitindo validar VeiculoService localmente sem depender de um servidor DB2 ativo nem do driver nativo.

Execução real (python -m src.main): exige o DDL de sql/01_create_tables.sql aplicado no esquema, .env preenchido e um ambiente com suporte ao driver ibm_db.

Integração no VS Code (.vscode/settings.json, .vscode/launch.json): define PYTHONPATH na raiz do projeto para o Test Explorer e configura o perfil de depuração Python: Concessionaria CLI com envFile apontando para .env.
