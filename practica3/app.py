from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB_PATH = "cursos.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_curso TEXT NOT NULL,
            instructor TEXT NOT NULL,
            creditos INTEGER NOT NULL,
            cupo_maximo INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Página principal con interfaz
@app.route("/")
def index():
    return render_template("index.html")

# API - Listar todos
@app.route("/cursos", methods=["GET"])
def obtener_cursos():
    conn = get_db()
    cursos = conn.execute("SELECT * FROM cursos").fetchall()
    conn.close()
    return jsonify([dict(c) for c in cursos]), 200

# API - Obtener uno
@app.route("/cursos/<int:id>", methods=["GET"])
def obtener_curso(id):
    conn = get_db()
    curso = conn.execute("SELECT * FROM cursos WHERE id = ?", (id,)).fetchone()
    conn.close()
    if curso is None:
        return jsonify({"error": "Curso no encontrado"}), 404
    return jsonify(dict(curso)), 200

# API - Crear
@app.route("/cursos", methods=["POST"])
def crear_curso():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Se requiere JSON"}), 400
    for field in ["nombre_curso", "instructor", "creditos", "cupo_maximo"]:
        if field not in data:
            return jsonify({"error": f"Campo requerido: {field}"}), 400
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO cursos (nombre_curso, instructor, creditos, cupo_maximo) VALUES (?, ?, ?, ?)",
        (data["nombre_curso"], data["instructor"], data["creditos"], data["cupo_maximo"])
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return jsonify({"mensaje": "Curso creado", "id": new_id}), 201

# API - Actualizar
@app.route("/cursos/<int:id>", methods=["PUT"])
def actualizar_curso(id):
    conn = get_db()
    curso = conn.execute("SELECT * FROM cursos WHERE id = ?", (id,)).fetchone()
    if curso is None:
        conn.close()
        return jsonify({"error": "Curso no encontrado"}), 404
    data = request.get_json()
    conn.execute(
        "UPDATE cursos SET nombre_curso=?, instructor=?, creditos=?, cupo_maximo=? WHERE id=?",
        (
            data.get("nombre_curso", curso["nombre_curso"]),
            data.get("instructor",   curso["instructor"]),
            data.get("creditos",     curso["creditos"]),
            data.get("cupo_maximo",  curso["cupo_maximo"]),
            id
        )
    )
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Curso actualizado"}), 200

# API - Eliminar
@app.route("/cursos/<int:id>", methods=["DELETE"])
def eliminar_curso(id):
    conn = get_db()
    curso = conn.execute("SELECT * FROM cursos WHERE id = ?", (id,)).fetchone()
    if curso is None:
        conn.close()
        return jsonify({"error": "Curso no encontrado"}), 404
    conn.execute("DELETE FROM cursos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Curso eliminado"}), 200

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
