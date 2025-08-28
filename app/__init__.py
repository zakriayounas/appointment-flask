from flask import Flask
from .routes import *  # import blueprints directly from __all__
from .database import db
from config import Config
from flask_cors import CORS  # <-- import this
from flasgger import Swagger  # <-- import Flasgger

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    Swagger(app)

    # Register CORS (enable for all routes)
    CORS(app)

    # Register all blueprints
    for bp in [auth_bp, doctor_bp, patient_bp, transaction_bp, appointment_bp, profile_bp]:
        app.register_blueprint(bp)

    return app
