# SCMI - Sistema de Controle de Manutenção Industrial

Sistema desktop desenvolvido em Python com interface gráfica **Tkinter** e banco de dados relacional **SQLite3**, seguindo a arquitetura em camadas (**Model-View-DAO**) para o controle de ativos e equipamentos industriais da Metalúrgica Nordeste S.A.

## Arquitetura do Projeto

```text
scmi-manutencao-senai/
├── database/
│   ├── db_manutencao_senai.db   # Banco de dados SQLite3
│   └── script_banco.sql         # Script DDL e carga inicial
├── src/
│   ├── conexao.py               # Gerenciamento de conexão com SQLite3
│   ├── dao.py                   # Operações CRUD parametrizadas
│   ├── excecoes.py              # Exceções personalizadas
│   └── modelo.py                # Classe Equipamento e validações
├── .gitignore
├── main.py                      # Interface gráfica (Tkinter)
└── README.md
```
## Equipe de Desenvolvimento (SENAI)

* **Integrante 1 (Back-end e Dados):** Guilherme Anjos e Daniel
* **Integrante 2 (Front-end e Interface):** Bruno
