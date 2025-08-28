from flask import Blueprint
from ..controllers.patient_controller import fetch_patients
# Define the blueprint for patient-related routes
patient_bp = Blueprint('patient_bp', __name__, url_prefix='/api/patients')

# Route to get all patients
@patient_bp.route('/', methods=['GET'])
def get_all_patients():
    return fetch_patients()