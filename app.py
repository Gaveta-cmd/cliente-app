import sqlite3
import os
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
DB = os.path.join(os.path.dirname(__file__), "clientes.db")


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nome      TEXT NOT NULL,
                email     TEXT,
                telefone  TEXT,
                cpf_cnpj  TEXT,
                criado_em TEXT DEFAULT (datetime('now', 'localtime'))
            )
        """)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/clientes", methods=["GET"])
def listar():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM clientes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/clientes", methods=["POST"])
def criar():
    data = request.get_json(force=True)
    nome = (data.get("nome") or "").strip()
    if not nome:
        return jsonify({"erro": "Nome é obrigatório"}), 400

    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO clientes (nome, email, telefone, cpf_cnpj) VALUES (?,?,?,?)",
            (nome, data.get("email", ""), data.get("telefone", ""), data.get("cpf_cnpj", "")),
        )
        new_id = cur.lastrowid
        row = conn.execute("SELECT * FROM clientes WHERE id=?", (new_id,)).fetchone()
    return jsonify(dict(row)), 201


@app.route("/api/clientes/<int:cliente_id>", methods=["DELETE"])
def deletar(cliente_id):
    with get_db() as conn:
        conn.execute("DELETE FROM clientes WHERE id=?", (cliente_id,))
    return jsonify({"ok": True})


if __name__ == "__main__":
    init_db()
    print("Servidor rodando em http://localhost:5000")
    app.run(debug=True, port=5000)
