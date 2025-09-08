from flask import Flask, jsonify, request
from pymongo import MongoClient
import os

app = Flask(__name__)

# connect to Mongo
mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(mongo_uri)
db = client["mydb"]
collection = db["items"]

@app.route("/api/items", methods=["GET"])
def get_items():
    items = list(collection.find({}, {"_id": 0}))
    return jsonify(items)

@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.json
    collection.insert_one(data)
    return jsonify({"message": "Item added!"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
