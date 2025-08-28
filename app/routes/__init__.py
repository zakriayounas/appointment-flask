# app/routes/__init__.py

from .appointment_routes import appointment_bp
from .auth_routes import auth_bp
from .doctor_routes import doctor_bp
from .patient_routes import patient_bp
from .transaction_routes import transaction_bp
from .profile_routes import profile_bp

__all__ = ['appointment_bp', 'auth_bp', 'doctor_bp', 'patient_bp', 'transaction_bp'  , "profile_bp"]
