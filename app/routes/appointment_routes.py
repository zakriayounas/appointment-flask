from flask import Blueprint
from app.controllers.appointment_controller import create_appointment , cancel_appointment , view_appointment_details , fetch_appointments
# Define the blueprint for appointment-related routes
appointment_bp = Blueprint('appointment_bp', __name__, url_prefix='/api/appointments')

# Example route: Get all appointments
@appointment_bp.route('/', methods=['GET'])
def get_all_appointments():
    return fetch_appointments()  # Logic for fetching all appointments

# Example route: Create a new appointment
@appointment_bp.route('/', methods=['POST'])
def add_appointment():
    return create_appointment()  # Logic for creating a new appointment

# Example route: Get a specific appointment by ID
@appointment_bp.route('/<int:id>', methods=['GET'])
def get_appointment_by_id(id):
    return view_appointment_details(id)  # Logic for fetching an appointment by ID

# Example route: Update a specific appointment by ID
@appointment_bp.route('/<int:id>', methods=['POST'])
def update_appointment(id):
    return cancel_appointment(id)  # Logic for updating an appointment by ID
