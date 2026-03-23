from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", "3306"))
    )

@app.route("/")
def home():
    return "Flask + MySQL funcionando na AWS!!!"

@app.route("/mensagens")
def listar_mensagens():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, texto FROM mensagens")
    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    return "<br>".join([f"ID: {r[0]} | Texto: {r[1]}" for r in resultados])
