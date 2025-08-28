from flask import Blueprint
from ..controllers.doctor_controller import fetch_doctors,create_doctor , remove_doctor , view_doctor_details, update_doctor_details
# Define the blueprint for doctor-related routes
doctor_bp = Blueprint('doctor_bp', __name__, url_prefix='/api/doctors')

# Route to get all doctors
@doctor_bp.route('/', methods=['GET'])
def get_all_doctors():
    return fetch_doctors()  # Logic to get all doctors

# Route to add a new doctor
@doctor_bp.route('/', methods=['POST'])
def add_doctor():
    return create_doctor()  # Logic to add a new doctor

# Route to get details of a specific doctor by ID
@doctor_bp.route('/<int:id>', methods=['GET'])
def get_doctor(id):
    return view_doctor_details(id)  # Logic to get a specific doctor

# Route to update a specific doctor by ID
@doctor_bp.route('/<int:id>', methods=['POST'])
def update_doctor(id):
    return update_doctor_details(id)# Logic to update a specific doctor

# Route to delete a doctor by ID
@doctor_bp.route('/<int:id>', methods=['DELETE'])
def delete_doctor(id):
    return remove_doctor()  # Logic to delete a specific doctor
