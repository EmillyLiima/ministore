# MiniStore | Sistema de gestão comercial

Projeto acadêmico de Análise e Desenvolvimento de Sistemas, desenvolvido a partir de uma base didática em Flask e MariaDB.

## Funcionalidades

- Dashboard e cadastro de clientes.
- Cadastro, edição, listagem e exclusão de categorias e produtos.
- Registro de vendas com itens, quantidades e cálculo do total.
- Persistência em banco de dados relacional.

## Tecnologias

Python · Flask · MariaDB · SQL · Jinja2 · HTML · CSS · JavaScript

## Executar localmente

Pré-requisitos: Python 3, Git e MariaDB em execução.

```bash
git clone https://github.com/EmillyLiima/ministore.git
cd ministore
python -m venv .venv
```

Ative o ambiente virtual (`.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux/macOS).

```bash
pip install -r requirements.txt
python setup.py
python app.py
```

Confira as configurações locais de conexão em `setup.py` e `database.py` antes de executar. Acesse http://127.0.0.1:5000.

## Organização

| Caminho | Responsabilidade |
|---|---|
| `app.py` | Inicialização e registro dos blueprints |
| `database.py` | Conexão com o banco |
| `setup.py` | Criação do esquema relacional |
| `clientes/`, `categorias/`, `produtos/`, `vendas/` | Módulos de negócio |
| `dashboard/` | Painel |
| `templates/`, `static/` | Interface web |

## Status e próximos passos

Projeto educacional para execução local. Antes de uma implantação pública, é necessário externalizar credenciais e chave de sessão, desativar o modo debug e revisar validações e testes.

## Créditos

Base didática: [repositório original do professor](https://github.com/gutosolar72/ministore). Os módulos de dashboard e clientes foram fornecidos na base acadêmica. Este repositório contém a versão de estudo e implementação dos módulos de categorias, produtos e vendas.
