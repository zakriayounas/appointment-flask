import jwt
from flask import jsonify , current_app
from app.models import Users
from werkzeug.security import  check_password_hash
from app.controllers.controller_utils import create_user
def register_user(data):
    user, error = create_user(data)

    if error:
        return jsonify({"success": False, "message": error}), 400

    user_data = user.to_dict()
    user_data.pop('password', None)

    return jsonify({
        "success": True,
        "message": "User created successfully",
        "user": user_data
    }), 201


def login_user(data):
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    user = Users.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password, password):
        return jsonify({
            "success": False,
            "message": "Invalid credentials"
        }), 401

    # Generate JWT token
    payload = {
        "userId": user.id,
        "email": user.email,
        "role": user.role,
    }
    token = jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')
    user_data = user.to_dict()
    user_data.pop('password', None)

    return jsonify({
        "success": True,
        "message": "Login successful.",
        "user": user_data,
        "token": token
    }), 200
