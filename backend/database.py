# database.py

from pymongo import MongoClient
from bson.objectid import ObjectId

# Conectar ao MongoDB (ajuste a URL conforme necessário)
client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
collection = db["todos"]

def inserir_todo(data):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def buscar_todos():
    todos = []
    for todo in collection.find():
        todo["_id"] = str(todo["_id"])
        todos.append(todo)
    return todos

def buscar_todo_por_id(todo_id):
    todo = collection.find_one({"_id": ObjectId(todo_id)})
    if todo:
        todo["_id"] = str(todo["_id"])
    return todo

def atualizar_todo(todo_id, data):
    result = collection.update_one({"_id": ObjectId(todo_id)}, {"$set": data})
    return result.modified_count > 0

def excluir_todo(todo_id):
    result = collection.delete_one({"_id": ObjectId(todo_id)})
    return result.deleted_count > 0
