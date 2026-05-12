from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enables the frontend to talk to this backend

# Simulated database
users = [
    {"name": "Dr. Smith", "email": "doc@test.com", "pass": "123", "role": "doctor"},
    {"name": "John Doe", "email": "pat@test.com", "pass": "123", "role": "patient"}
]

@app.route('/register', methods=['POST'])
def register():
    # Use .form because your JS sends FormData
    name = request.form.get('name')
    email = request.form.get('email')
    role = request.form.get('role')
    password = request.form.get('pass')
    
    users.append({"name": name, "email": email, "role": role, "pass": password})
    return jsonify({"message": "User registered"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('pass')

    # Find user in list
    user = next((u for u in users if u['email'] == email and u['pass'] == password), None)

    if user:
        return jsonify({
            "name": user['name'],
            "email": user['email'],
            "role": user['role'] # Must be exactly 'doctor' or 'patient'
        }), 200
    
    return jsonify({"error": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(port=5000, debug=True)