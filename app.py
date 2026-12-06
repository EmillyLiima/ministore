# app.py
import os
import secrets
from flask import Flask
from clientes.routes import clientes_bp
from dashboard.routes import dashboard_bp
from categorias.routes import categorias_bp
from produtos.routes import produtos_bp
from vendas.routes import vendas_bp

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

app.register_blueprint(clientes_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(categorias_bp, url_prefix='/categorias')
app.register_blueprint(produtos_bp, url_prefix='/produtos')
app.register_blueprint(vendas_bp, url_prefix='/vendas')


if __name__ == '__main__':
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
