from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Bienvenido al Sistema de Gestión de Estudiantes</h1>"

@app.route("/curso")
def acerca_de():
    datos = {
        "curso": "Gestión de Estudiantes",
        "semestre": "TI-2025",
        "estudiante": "Edwin Osco Quispe"
    }
    return jsonify(datos)

# Lista inicial de estudiantes
estudiantes = [
    {"id": 1, "nombre": "Ana Flores", "carrera": "auditoría"},
    {"id": 2, "nombre": "Luis Loza", "carrera": "sistemas"},
    {"id": 3, "nombre": "Marta Pinto", "carrera": "derecho"}
]

# GET - Obtener todos los estudiantes
@app.route("/api/estudiantes/", methods=['GET'])
def listar_estudiantes():
    return jsonify(estudiantes)

# GET - Obtener un estudiante específico por ID
@app.route("/api/estudiantes/<int:estudiante_id>", methods=['GET'])
def obtener_estudiante(estudiante_id):
    estudiante = next((e for e in estudiantes if e['id'] == estudiante_id), None)
    if estudiante:
        return jsonify(estudiante)
    return jsonify({'error': 'Estudiante no encontrado'}), 404

# POST - Crear un nuevo estudiante
@app.route("/api/estudiantes", methods=['POST'])
def crear_estudiante():
    nuevo_estudiante = {
        "id": len(estudiantes) + 1,
        "nombre": request.json.get("nombre", ""),
        "edad": request.json.get("edad", 0)
    }
    estudiantes.append(nuevo_estudiante)
    return jsonify({
        "mensaje": "Estudiante creado correctamente",
        "estudiante": nuevo_estudiante
    }), 201

# DELETE - Eliminar un estudiante por ID
@app.route("/api/estudiantes/<int:estudiante_id>", methods=['DELETE'])
def eliminar_estudiante(estudiante_id):
    global estudiantes
    estudiante = next((e for e in estudiantes if e['id'] == estudiante_id), None)
    if estudiante:
        estudiantes = [e for e in estudiantes if e['id'] != estudiante_id]
        return jsonify({'mensaje': 'Estudiante eliminado correctamente'}), 200
    return jsonify({'error': 'Estudiante no encontrado'}), 404

if __name__ == "__main__":
    app.run(debug=True)
