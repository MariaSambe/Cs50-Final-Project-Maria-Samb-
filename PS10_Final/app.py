"""
CS50 Final Project: Dashboard Saúde & Finanças
Autor: Maria Sambé
Descrição: Dashboard web que integra indicadores de saúde (IMC, passos) 
           e finanças pessoais (saldo, despesas) numa interface unificada.
"""

from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'cs50_maria_sambe_2025'

# Configuração da base de dados
DATABASE = 'dashboard.db'

def get_db():
    """Conecta à base de dados SQLite"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa a base de dados com as tabelas necessárias"""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            peso REAL,
            altura REAL,
            meta_passos INTEGER DEFAULT 10000
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS registos_saude (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            data TEXT,
            passos INTEGER,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS financas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            data TEXT,
            descricao TEXT,
            valor REAL,
            tipo TEXT,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
    ''')
    conn.commit()
    conn.close()

def calcular_imc(peso, altura):
    """Calcula o Índice de Massa Corporal"""
    if altura > 0:
        return round(peso / (altura ** 2), 2)
    return 0

def classificar_imc(imc):
    """Classifica o IMC conforme a OMS"""
    if imc < 18.5:
        return "Abaixo do peso", "warning"
    elif imc < 25:
        return "Peso normal", "success"
    elif imc < 30:
        return "Excesso de peso", "warning"
    else:
        return "Obesidade", "danger"

@app.route("/")
def index():
    """Página inicial - redireciona para o dashboard"""
    return redirect(url_for('dashboard'))

@app.route("/dashboard")
def dashboard():
    """Dashboard principal com todos os indicadores"""
    # Dados de exemplo (em produção viriam da base de dados)
    dados = {
        "nome": "Maria",
        "peso": 65,
        "altura": 1.65,
        "imc": 0,
        "imc_classe": "",
        "imc_cor": "",
        "passos_hoje": 8500,
        "meta_passos": 10000,
        "passos_percentagem": 0,
        "saldo": 1250.50,
        "receitas": 2000,
        "despesas": 749.50,
        "ultimas_transacoes": [
            {"descricao": "Salário", "valor": 2000, "tipo": "receita"},
            {"descricao": "Supermercado", "valor": -150, "tipo": "despesa"},
            {"descricao": "Eletricidade", "valor": -85, "tipo": "despesa"},
            {"descricao": "Transportes", "valor": -50, "tipo": "despesa"},
        ]
    }
    
    # Calcular IMC
    dados["imc"] = calcular_imc(dados["peso"], dados["altura"])
    dados["imc_classe"], dados["imc_cor"] = classificar_imc(dados["imc"])
    
    # Calcular percentagem de passos
    dados["passos_percentagem"] = min(100, int((dados["passos_hoje"] / dados["meta_passos"]) * 100))
    
    return render_template("dashboard.html", dados=dados)

@app.route("/saude")
def saude():
    """Página dedicada aos indicadores de saúde"""
    return render_template("saude.html")

@app.route("/financas")
def financas():
    """Página dedicada às finanças pessoais"""
    return render_template("financas.html")

@app.route("/sobre")
def sobre():
    """Página sobre o projeto"""
    return render_template("sobre.html")

# Inicializar a base de dados ao arrancar
init_db()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
