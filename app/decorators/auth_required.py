from functools import wraps
from flask import request, jsonify, g
from app.utils.jwt import decode_token

def _parse_token():
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        decoded = decode_token(token)
        if decoded:
            g.current_user = decoded
            return None  # no error
        return {"success": False, "message": "Invalid or expired token"}, 401
    return {"success": False, "message": "Missing Authorization header"}, 401

def auth_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        error = _parse_token()
        if error:
            return jsonify(error[0]), error[1]
        return f(*args, **kwargs)
    return decorated_function

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            error = _parse_token()
            if error:
                return jsonify(error[0]), error[1]

            user_role = g.current_user.get("role")
            if user_role not in roles:
                return jsonify({"success": False, "message": "Unauthorized role"}), 403

            return f(*args, **kwargs)
        return decorated_function
    return decorator
