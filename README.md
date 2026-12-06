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

Configure as variáveis de ambiente conforme necessário antes de executar:

| Variável | Finalidade |
|---|---|
| `DB_HOST` | Servidor MariaDB local |
| `DB_ADMIN_USER`, `DB_ADMIN_PASSWORD` | Conta administrativa para criar o esquema |
| `DB_APP_PASSWORD` | Senha opcional para criar a conta dedicada `ministore` |
| `DB_USER`, `DB_PASSWORD` | Credenciais usadas pela aplicação |
| `FLASK_SECRET_KEY` | Chave de sessão estável e exclusiva do ambiente |
| `FLASK_DEBUG` | Use `1` apenas para depuração local |

Para usar a conta dedicada, configure `DB_USER=ministore` e `DB_PASSWORD` com a senha escolhida em `DB_APP_PASSWORD`. As variáveis devem ser exportadas no terminal; arquivos `.env` não são carregados automaticamente. Acesse http://127.0.0.1:5000.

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

Projeto educacional para execução local. A configuração por ambiente foi introduzida e o modo debug está desativado por padrão. Antes de uma implantação pública, revise autenticação, CSRF, validações e testes, utilize uma conta de banco com privilégios mínimos e substitua quaisquer credenciais antigas que tenham sido utilizadas. As alterações ainda precisam de testes de execução com MariaDB.

## Créditos

Base didática: [repositório original do professor](https://github.com/gutosolar72/ministore). Os módulos de dashboard e clientes foram fornecidos na base acadêmica. Este repositório contém a versão de estudo e implementação dos módulos de categorias, produtos e vendas.
