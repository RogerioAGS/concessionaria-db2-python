# Concessionária DB2 (Python + Web TypeScript)

Sistema de cadastro e consulta de veículos em **IBM DB2**, originalmente construído em **Python (CLI)** com arquitetura em camadas e agora modernizado com uma **interface Web responsiva em HTML, CSS e TypeScript**.

## 🚀 Funcionalidades

### Backend / CLI (Python + IBM DB2)
- Cadastro e consulta de veículos no schema `CONCESSIONARIA.VEICULOS`.
- Validações de domínio (placa, chassi com 17 caracteres, ano, preço e status).
- Acesso a dados parametrizado via `ibm_db` com controle de transação (`commit` / `rollback`).
- Menu interativo via linha de comando (`CLI`).
- Testes unitários isolados com `unittest` e `MagicMock`[cite: 9].

### Frontend Web (HTML, CSS e TypeScript)
- Painel com **KPIs em tempo real** (Total de Veículos, Disponíveis, Reservados e Vendidos).
- Formulário de cadastro com validações e contador dinâmico de chassi (`0/17`).
- Tabela de estoque com filtros por **busca (placa/modelo)**, **marca** e **status**.
- Alteração rápida de status por linha e exclusão de registros.
- Persistência em **LocalStorage** (modo demonstração desacoplado do banco).

---

## 🗂️ Estrutura do Repositório

```text
concessionaria-db2-python/
├── .vscode/                        # Configurações do VS Code para testes e debug
├── sql/
│   └── 01_create_tables.sql        # DDL da tabela CONCESSIONARIA.VEICULOS e índices
├── src/
│   ├── config/
│   │   └── database.py             # Leitura do .env (Db2Config) e conexão (get_db2_connection)
│   ├── models/
│   │   └── veiculo.py              # Entidade Veiculo e validações de domínio
│   ├── repositories/
│   │   └── veiculo_repository.py   # Acesso a dados via ibm_db (commit/rollback)
│   ├── services/
│   │   └── veiculo_service.py      # Regras de negócio (conversão de preço, placa duplicada)
│   └── main.py                     # Menu interativo CLI
├── tests/
│   └── test_veiculo_service.py     # Testes unitários com unittest e MagicMock
├── web/
│   ├── dist/
│   │   └── app.js                  # JavaScript compilado pelo TypeScript
│   ├── src/
│   │   └── app.ts                  # Lógica da interface web em TypeScript
│   ├── index.html                  # Estrutura da página web
│   ├── styles.css                  # Estilização responsiva
│   ├── package.json                # Dependências do TypeScript
│   ├── package-lock.json
│   └── tsconfig.json               # Configuração do compilador TypeScript
├── .env.example                    # Modelo de variáveis de ambiente
├── .gitignore
├── README.md
└── requirements.txt

🛠️ Tecnologias Utilizadas
Backend / CLI: Python, ibm_db, python-dotenv, unittest / MagicMock[cite: 9, 10]

Banco de Dados: IBM DB2 (SQL)[cite: 9]

Frontend: HTML5, CSS3, TypeScript (tsc), LocalStorage
