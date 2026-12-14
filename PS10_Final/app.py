"""
CS50 Final Project: Dashboard Saúde & Finanças
Autor: Maria Sambé
Descrição: Dashboard web que integra indicadores de saúde (IMC, passos)
           e finanças pessoais (saldo, receitas e despesas) numa
           interface unificada.

AI assistance citation / Citação de assistência de IA:
The original idea, page structure and visual design are Maria Sambé's.
An AI assistant (Muse) helped finish and review the implementation in
this file, including connecting SQLite, adding validated POST forms,
environment-based configuration and automated tests. Maria should review,
understand and be able to explain this code before submitting it.
"""

from datetime import date
import os
from pathlib import Path
import sqlite3

from flask import Flask, current_app, flash, redirect, render_template, request, url_for


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE = BASE_DIR / "dashboard.db"


# AI assistance: application factory and environment-based configuration were
# added so tests can use a temporary database without touching real data.
def create_app(database_path=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "dev-only-change-me-before-deploying"
    )
    app.config["DATABASE"] = str(
        database_path or os.environ.get("DATABASE_PATH", DEFAULT_DATABASE)
    )
    app.config["DATABASE_INITIALIZED"] = False

    @app.before_request
    def ensure_database():
        if not current_app.config["DATABASE_INITIALIZED"]:
            init_db()
            current_app.config["DATABASE_INITIALIZED"] = True

    register_routes(app)
    return app


def get_db():
    """Connect to the SQLite database configured for this application."""
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# AI assistance: database initialization now seeds clearly labelled demo data
# only when there is no user profile yet.
def init_db():
    """Create tables and, only for an empty database, demo data."""
    conn = get_db()
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                peso REAL,
                altura REAL,
                meta_passos INTEGER DEFAULT 10000
            );

            CREATE TABLE IF NOT EXISTS registos_saude (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                passos INTEGER NOT NULL,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            );

            CREATE TABLE IF NOT EXISTS financas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                tipo TEXT NOT NULL CHECK (tipo IN ('receita', 'despesa')),
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            );
            """
        )

        existing_user = conn.execute("SELECT id FROM usuarios LIMIT 1").fetchone()
        if existing_user is None:
            today = date.today().isoformat()
            cursor = conn.execute(
                """
                INSERT INTO usuarios (nome, peso, altura, meta_passos)
                VALUES (?, ?, ?, ?)
                """,
                ("Maria (demonstração)", 65, 1.65, 10000),
            )
            user_id = cursor.lastrowid
            conn.execute(
                """
                INSERT INTO registos_saude (usuario_id, data, passos)
                VALUES (?, ?, ?)
                """,
                (user_id, today, 8500),
            )
            conn.executemany(
                """
                INSERT INTO financas (usuario_id, data, descricao, valor, tipo)
                VALUES (?, ?, ?, ?, ?)
                """,
                [
                    (user_id, today, "[Demonstração] Salário", 2000, "receita"),
                    (user_id, today, "[Demonstração] Supermercado", 150, "despesa"),
                    (user_id, today, "[Demonstração] Eletricidade", 85, "despesa"),
                    (user_id, today, "[Demonstração] Transportes", 50, "despesa"),
                    (user_id, today, "[Demonstração] Outras despesas", 464.50, "despesa"),
                ],
            )
        conn.commit()
    finally:
        conn.close()


def calcular_imc(peso, altura):
    """Calculate body mass index, returning 0 for invalid measurements."""
    try:
        peso = float(peso)
        altura = float(altura)
    except (TypeError, ValueError):
        return 0
    if peso <= 0 or altura <= 0:
        return 0
    return round(peso / (altura**2), 2)


def classificar_imc(imc):
    """Classify BMI using the adult WHO ranges used in the original project."""
    if imc <= 0:
        return "Sem dados", "warning"
    if imc < 18.5:
        return "Abaixo do peso", "warning"
    if imc < 25:
        return "Peso normal", "success"
    if imc < 30:
        return "Excesso de peso", "warning"
    return "Obesidade", "danger"


# AI assistance: small parsing/validation helpers were added for form input.
def parse_float(value):
    """Parse a decimal number accepting either a dot or a comma."""
    if value is None:
        raise ValueError
    return float(str(value).strip().replace(",", "."))


def parse_date(value):
    """Parse and validate an ISO date that is not in the future."""
    parsed = date.fromisoformat((value or "").strip())
    if parsed > date.today():
        raise ValueError
    return parsed.isoformat()


def get_profile(conn):
    return conn.execute("SELECT * FROM usuarios ORDER BY id LIMIT 1").fetchone()


def get_dashboard_data(conn):
    """Read all dashboard indicators from SQLite."""
    profile = get_profile(conn)
    today = date.today().isoformat()

    steps_row = conn.execute(
        """
        SELECT passos FROM registos_saude
        WHERE usuario_id = ? AND data = ?
        ORDER BY id DESC LIMIT 1
        """,
        (profile["id"], today),
    ).fetchone()
    passos_hoje = steps_row["passos"] if steps_row else 0
    meta_passos = profile["meta_passos"] or 10000

    totals = conn.execute(
        """
        SELECT
            COALESCE(SUM(CASE WHEN tipo = 'receita' THEN valor ELSE 0 END), 0)
                AS receitas,
            COALESCE(SUM(CASE WHEN tipo = 'despesa' THEN valor ELSE 0 END), 0)
                AS despesas
        FROM financas
        WHERE usuario_id = ?
        """,
        (profile["id"],),
    ).fetchone()
    receitas = round(totals["receitas"], 2)
    despesas = round(totals["despesas"], 2)
    saldo = round(receitas - despesas, 2)

    transactions = conn.execute(
        """
        SELECT data, descricao, valor, tipo FROM financas
        WHERE usuario_id = ?
        ORDER BY data DESC, id DESC
        LIMIT 5
        """,
        (profile["id"],),
    ).fetchall()

    imc = calcular_imc(profile["peso"], profile["altura"])
    imc_classe, imc_cor = classificar_imc(imc)

    return {
        "nome": profile["nome"],
        "peso": profile["peso"],
        "altura": profile["altura"],
        "imc": imc,
        "imc_classe": imc_classe,
        "imc_cor": imc_cor,
        "passos_hoje": passos_hoje,
        "meta_passos": meta_passos,
        "passos_percentagem": min(100, int((passos_hoje / meta_passos) * 100))
        if meta_passos
        else 0,
        "saldo": saldo,
        "receitas": receitas,
        "despesas": despesas,
        "financas_estado": "Positivo" if saldo >= 0 else "Negativo",
        "ultimas_transacoes": transactions,
        "dados_demonstracao": "(demonstração)" in profile["nome"]
        or any("[Demonstração]" in item["descricao"] for item in transactions),
    }


def register_routes(app):
    @app.route("/")
    def index():
        """Redirect the home page to the dashboard."""
        return redirect(url_for("dashboard"))

    @app.route("/dashboard")
    def dashboard():
        """Show health and finance indicators read from SQLite."""
        conn = get_db()
        try:
            dados = get_dashboard_data(conn)
        finally:
            conn.close()
        return render_template("dashboard.html", dados=dados)

    # AI assistance: the health route now saves the profile and daily steps.
    @app.route("/saude", methods=["GET", "POST"])
    def saude():
        conn = get_db()
        try:
            profile = get_profile(conn)

            if request.method == "POST":
                action = request.form.get("action")
                try:
                    if action == "perfil":
                        nome = request.form.get("nome", "").strip()
                        peso = parse_float(request.form.get("peso"))
                        altura = parse_float(request.form.get("altura"))
                        meta_passos = int(request.form.get("meta_passos", ""))

                        if not nome or len(nome) > 80:
                            raise ValueError("Indica um nome com até 80 caracteres.")
                        if not 20 <= peso <= 500:
                            raise ValueError("O peso deve estar entre 20 e 500 kg.")
                        if not 0.5 <= altura <= 2.5:
                            raise ValueError("A altura deve estar entre 0,50 e 2,50 m.")
                        if not 1000 <= meta_passos <= 100000:
                            raise ValueError(
                                "A meta de passos deve estar entre 1.000 e 100.000."
                            )

                        conn.execute(
                            """
                            UPDATE usuarios
                            SET nome = ?, peso = ?, altura = ?, meta_passos = ?
                            WHERE id = ?
                            """,
                            (nome, peso, altura, meta_passos, profile["id"]),
                        )
                        conn.commit()
                        flash("Perfil de saúde guardado.", "success")
                        return redirect(url_for("saude"))

                    if action == "passos":
                        data_registo = parse_date(request.form.get("data"))
                        passos = int(request.form.get("passos", ""))
                        if not 0 <= passos <= 200000:
                            raise ValueError(
                                "Os passos devem estar entre 0 e 200.000."
                            )

                        existing = conn.execute(
                            """
                            SELECT id FROM registos_saude
                            WHERE usuario_id = ? AND data = ?
                            """,
                            (profile["id"], data_registo),
                        ).fetchone()
                        if existing:
                            conn.execute(
                                "UPDATE registos_saude SET passos = ? WHERE id = ?",
                                (passos, existing["id"]),
                            )
                        else:
                            conn.execute(
                                """
                                INSERT INTO registos_saude
                                    (usuario_id, data, passos)
                                VALUES (?, ?, ?)
                                """,
                                (profile["id"], data_registo, passos),
                            )
                        conn.commit()
                        flash("Registo de passos guardado.", "success")
                        return redirect(url_for("saude"))

                    raise ValueError("Ação inválida.")
                except (TypeError, ValueError) as error:
                    conn.rollback()
                    message = str(error) or "Verifica os valores introduzidos."
                    if "invalid literal" in message or "could not convert" in message:
                        message = "Verifica os valores introduzidos."
                    flash(message, "error")
                    return redirect(url_for("saude"))

            historico = conn.execute(
                """
                SELECT data, passos FROM registos_saude
                WHERE usuario_id = ?
                ORDER BY data DESC, id DESC
                LIMIT 7
                """,
                (profile["id"],),
            ).fetchall()
            imc = calcular_imc(profile["peso"], profile["altura"])
            imc_classe, imc_cor = classificar_imc(imc)
            return render_template(
                "saude.html",
                perfil=profile,
                historico=historico,
                hoje=date.today().isoformat(),
                imc=imc,
                imc_classe=imc_classe,
                imc_cor=imc_cor,
            )
        finally:
            conn.close()

    # AI assistance: the finance route now saves income and expense records.
    @app.route("/financas", methods=["GET", "POST"])
    def financas():
        conn = get_db()
        try:
            profile = get_profile(conn)

            if request.method == "POST":
                try:
                    data_registo = parse_date(request.form.get("data"))
                    descricao = request.form.get("descricao", "").strip()
                    valor = parse_float(request.form.get("valor"))
                    tipo = request.form.get("tipo", "")

                    if not descricao or len(descricao) > 120:
                        raise ValueError(
                            "Indica uma descrição com até 120 caracteres."
                        )
                    if not 0 < valor <= 1000000000:
                        raise ValueError("O valor deve ser maior do que zero.")
                    if tipo not in {"receita", "despesa"}:
                        raise ValueError("Escolhe receita ou despesa.")

                    conn.execute(
                        """
                        INSERT INTO financas
                            (usuario_id, data, descricao, valor, tipo)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            profile["id"],
                            data_registo,
                            descricao,
                            round(valor, 2),
                            tipo,
                        ),
                    )
                    conn.commit()
                    flash("Transação guardada.", "success")
                except (TypeError, ValueError) as error:
                    conn.rollback()
                    message = str(error) or "Verifica os valores introduzidos."
                    if "could not convert" in message:
                        message = "Verifica os valores introduzidos."
                    flash(message, "error")
                return redirect(url_for("financas"))

            dados = get_dashboard_data(conn)
            return render_template(
                "financas.html",
                dados=dados,
                hoje=date.today().isoformat(),
            )
        finally:
            conn.close()

    @app.route("/sobre")
    def sobre():
        """Show information about the project."""
        return render_template("sobre.html")


app = create_app()


if __name__ == "__main__":
    # AI assistance: debug mode is opt-in through the environment.
    debug = os.environ.get("FLASK_DEBUG", "").lower() in {"1", "true", "yes"}
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(debug=debug, host=host, port=port)
