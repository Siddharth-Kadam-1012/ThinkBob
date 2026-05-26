import sqlite3
import json
import os
import logging
import hmac
import pyotp
import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from functools import wraps
from flask import Flask, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from cryptography.hazmat.primitives import serialization

# Structured audit logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    handlers=[logging.StreamHandler()]
)
audit_logger = logging.getLogger("audit")

app = Flask(__name__)

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=[]
)

# Secrets loaded securely
API_KEY = os.getenv("API_KEY")

# RSA keys for asymmetric JWT signing (RS256)
_private_key_path = os.getenv("JWT_PRIVATE_KEY_PATH")
_public_key_path = os.getenv("JWT_PUBLIC_KEY_PATH")

if not _private_key_path or not _public_key_path:
    raise RuntimeError("JWT_PRIVATE_KEY_PATH and JWT_PUBLIC_KEY_PATH must be set")

with open(_private_key_path, "rb") as f:
    JWT_PRIVATE_KEY = serialization.load_pem_private_key(f.read(), password=None)

with open(_public_key_path, "rb") as f:
    JWT_PUBLIC_KEY = serialization.load_pem_public_key(f.read())


@app.after_request
def set_security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

def verify_password(password, stored_hash):
    return bcrypt.checkpw(password.encode(), stored_hash)

def create_token(username, role):
    payload = {
        "sub": username,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        "iat": datetime.now(timezone.utc)
    }
    return jwt.encode(payload, JWT_PRIVATE_KEY, algorithm="RS256")

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid token"}), 401
        token = auth_header.split(" ", 1)[1]
        try:
            payload = jwt.decode(token, JWT_PUBLIC_KEY, algorithms=["RS256"])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            audit_logger.warning("auth_failure: invalid or expired token from ip=%s", request.remote_addr)
            return jsonify({"error": "Invalid or expired token"}), 401
        request.current_user = payload
        return f(*args, **kwargs)
    return decorated

@app.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Missing credentials"}), 400

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Secure parameterized query
    cursor.execute(
        "SELECT password_hash, role FROM users WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    if not user:
        audit_logger.warning("login_failure: unknown user=%s ip=%s", username, request.remote_addr)
        return jsonify({"error": "Invalid credentials"}), 401

    stored_hash, role = user

    if not verify_password(password, stored_hash):
        audit_logger.warning("login_failure: bad password user=%s ip=%s", username, request.remote_addr)
        return jsonify({"error": "Invalid credentials"}), 401

    audit_logger.info("login_success: user=%s ip=%s", username, request.remote_addr)

    token = create_token(username, role)

    return jsonify({
        "message": "Login successful",
        "token": token
    })

@app.route("/process", methods=["POST"])
def process_data():
    try:
        data = request.get_json()

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid input"}), 400

        return jsonify({"received": data})

    except json.JSONDecodeError:
        return jsonify({"error": "Malformed JSON"}), 400

@app.route("/admin", methods=["POST"])
@limiter.limit("5 per minute")
@require_auth
def admin():
    user = request.current_user

    # Access control based on authenticated identity from JWT
    if user.get("role") != "admin":
        audit_logger.warning("access_denied: user=%s attempted admin access ip=%s", user.get("sub"), request.remote_addr)
        return jsonify({"error": "Unauthorized"}), 403

    # MFA verification required for admin operations
    data = request.get_json()
    totp_code = data.get("totp_code") if data else None

    if not totp_code:
        return jsonify({"error": "MFA code required"}), 403

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT totp_secret FROM users WHERE username=?", (user["sub"],))
    result = cursor.fetchone()
    conn.close()

    if not result or not result[0]:
        return jsonify({"error": "MFA not configured"}), 403

    totp = pyotp.TOTP(result[0])
    if not totp.verify(totp_code):
        audit_logger.warning("mfa_failure: user=%s invalid TOTP ip=%s", user["sub"], request.remote_addr)
        return jsonify({"error": "Invalid MFA code"}), 403

    audit_logger.info("admin_action: user=%s authenticated with MFA ip=%s", user["sub"], request.remote_addr)
    return jsonify({"message": "Welcome Admin"})

if __name__ == "__main__":
    app.run(debug=False)