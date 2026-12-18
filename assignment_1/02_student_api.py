
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)

# Sample student score data
students = [
    {"name": "Amit", "score": 85},
    {"name": "Priya", "score": 90},
    {"name": "Rahul", "score": 75},
    {"name": "Sneha", "score": 95},
    {"name": "Neha", "score": 80}
]

# Create API endpoint
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

# Start the API server
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
