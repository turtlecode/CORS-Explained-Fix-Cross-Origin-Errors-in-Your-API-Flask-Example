from flask import Flask, jsonify, request
from flask_cors import CORS  

app = Flask(__name__)
CORS(app, resources={r"/tasks": {"origins": "http://127.0.0.1:5500"}})

tasks = [{"id": 1, "task": "Learn Python"}]

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

if __name__ == '__main__':
    app.run(debug=True)
