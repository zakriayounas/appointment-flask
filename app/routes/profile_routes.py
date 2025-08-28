from flask import Blueprint
from app.controllers.profile_controller import view_profile , update_profile
# Define the blueprint for appointment-related routes
profile_bp = Blueprint('profile_bp', __name__, url_prefix='/api/profile')

# Example route: Get all appointments
@profile_bp.route('/', methods=['GET'])
def get_profile_details():
    return view_profile()  # Logic for fetching all appointments

# Example route: Create a new appointment
@profile_bp.route('/', methods=['POST'])
def update_profile_details():
    return update_profile()  # Logic for creating a new appointment
