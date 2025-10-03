# app.py

from flask import Flask, request, jsonify
from flask_cors import CORS
import database

app = Flask(__name__)
CORS(app)

@app.route("/todos", methods=["GET"])
def get_todos():
    todos = database.buscar_todos()
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.json
    todo_id = database.inserir_todo(data)
    return jsonify({"_id": todo_id}), 201

@app.route("/todos/<todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.json
    success = database.atualizar_todo(todo_id, data)
    if success:
        return jsonify({"message": "Atualizado com sucesso"})
    return jsonify({"error": "Todo não encontrado"}), 404

@app.route("/todos/<todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    success = database.excluir_todo(todo_id)
    if success:
        return jsonify({"message": "Deletado com sucesso"})
    return jsonify({"error": "Todo não encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)
