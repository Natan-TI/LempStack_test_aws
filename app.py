from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="lempuser",
        password=os.getenv("DB_PASSWORD"),
        database="lempdb"
    )

@app.route("/")
def home():
    return "Flask + MySQL funcionando"

@app.route("/mensagens")
def listar_mensagens():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, texto FROM mensagens")
    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    resposta = ""
    for linha in resultados:
        resposta += f"ID: {linha[0]} | Texto: {linha[1]}<br>"

    return resposta

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)