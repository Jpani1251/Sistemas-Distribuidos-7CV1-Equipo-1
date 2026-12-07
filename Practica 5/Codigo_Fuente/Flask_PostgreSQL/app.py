from flask import Flask
import psycopg2
import os

app = Flask(__name__)

@app.route("/")
def inicio():
    try:
        conexion = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        cursor = conexion.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]

        cursor.close()
        conexion.close()

        return f"""
        <h1>Aplicacion Flask con PostgreSQL</h1>
        <h2>Instituto Politecnico Nacional</h2>
        <h3>Escuela Superior de Computo</h3>
        <p>Alumno: Carlos Antonio Hern&aacute;ndez Villeda</p>
        <p>Materia: Sistemas Distribuidos y Computo en la Nube</p>
        <p>Conexion exitosa con PostgreSQL.</p>
        <p>Version: {version}</p>
        """

    except Exception as error:
        return f"Error de conexion: {error}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)