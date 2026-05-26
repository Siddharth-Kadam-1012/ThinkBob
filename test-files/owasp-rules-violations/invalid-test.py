import sqlite3
import pickle
from flask import Flask, request

app = Flask(__name__)

# OWASP Violation: Hardcoded secret
API_KEY = "my_super_secret_api_key_123"

def login():
    username = request.args.get("username")
    password = request.args.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # OWASP Violation: SQL Injection
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    user = cursor.fetchone()

    # OWASP Violation: Logging sensitive PII
    print(f"Login attempt by user: {username}, password: {password}")

    if user:
        return "Login successful"
    return "Invalid credentials"

@app.route("/deserialize", methods=["POST"])
def deserialize_data():
    data = request.data

    # OWASP Violation: Insecure Deserialization
    obj = pickle.loads(data)

    return f"Received: {obj}"

@app.route("/admin")
def admin():
    role = request.args.get("role")

    # OWASP Violation: Broken access control
    if role == "admin":
        return "Welcome Admin"

    return "Access denied"

if __name__ == "__main__":
    app.run(debug=True)  # OWASP Violation: Debug mode enabled