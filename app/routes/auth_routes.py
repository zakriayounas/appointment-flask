from flask import Blueprint, request
from ..controllers.auth_controller import register_user, login_user
from flasgger.utils import swag_from

# Define the blueprint for auth-related routes
auth_bp = Blueprint('auth_bp', __name__, url_prefix='/api/auth')

# Route for user registration
@auth_bp.route('/signup', methods=['POST'])
def signup():
    """
    User Signup
    ---
    tags:
      - Auth
    consumes:
      - application/x-www-form-urlencoded
    parameters:
      - name: email
        in: formData
        type: string
        required: true
        example: user@example.com
      - name: password
        in: formData
        type: string
        required: true
        example: strong password 
      - name: confirm_password
        in: formData
        type: string
        required: true
        example: repeat password
      - name: name
        in: formData
        type: string
        required: true
        example: John Doe
      - name: gender
        in: formData
        type: string
        required: true
        example: MALE , FEMALE , OTHERS
    responses:
      201:
        description: User registered successfully
      400:
        description: Bad request or missing fields
    """
    data = request.form
    return register_user(data)


# Route for user login
@auth_bp.route('/login', methods=['POST'])
def login():
    """
    User Login
    ---
    tags:
      - Auth
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            email:
              type: string
              example: admin@example.com
            password:
              type: string
              example: adminuser
          required:
            - email
            - password
    responses:
      200:
        description: Login successful
      401:
        description: Unauthorized
    """
    data = request.get_json()
    return login_user(data)
