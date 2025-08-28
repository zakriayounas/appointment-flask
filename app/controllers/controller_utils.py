from werkzeug.security import generate_password_hash
from app.models import Users , Doctors , Appointments  # Assuming you have a Doctors model
from app.database import db
from app.utils.user_helper import generate_profile_color  # adjust as needed
from datetime import datetime, timedelta
from .file_controller import upload_profile_picture
from flask import request
# create_user function to handle user creation
def create_user(data, role="PATIENT"):
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirm_password')
    name = data.get('name')
    gender = data.get('gender')
    image_file = request.files.get('profileImage')


    # Validate required fields
    if not all([email, password, confirm_password, name , gender]):
        return None, "Missing required fields (email, password, confirm_password, name , gender)"

    if password != confirm_password:
        return None, "Passwords do not match"

    # Check for duplicate email
    if Users.query.filter_by(email=email).first():
        return None, "Email already registered"

    # Hash password and create user
    hashed_password = generate_password_hash(password)
    profile_color = generate_profile_color()

    profile_pic_url = None
    profile_pic_public_id = None
    
    if image_file:
        upload_result = upload_profile_picture(image_file)
        if upload_result["success"]:
            profile_pic_url = upload_result["url"]
            profile_pic_public_id = upload_result["public_id"]
            print(profile_pic_url , profile_pic_public_id)
        else:
            return None, upload_result["message"]
    
    new_user = Users(
        email=email,
        name=name,
        password=hashed_password,
        profileColor=profile_color,
        role=role,
        gender=gender ,
        profileImage=profile_pic_url,
        profilePublicId=profile_pic_public_id
    )

    db.session.add(new_user)
    db.session.commit()

    return new_user, None


# check if doctor exists by id
def check_doctor_exists(doctor_id):
    doctor = Doctors.query.filter_by(id=doctor_id).first()
    if not doctor:
        return None, "Doctor not found"
    return doctor, None


# check if doctor has appointment available
def check_doctor_appointment_availability(doctor_id, appointment_date):
    # Check for existing appointments
    existing_appointment = db.session.query(Appointments).filter(
        Appointments.appointmentDate == appointment_date,
        Appointments.doctorId == doctor_id,
        Appointments.isCancel == False  # Exclude canceled appointments
    ).first()

    if existing_appointment:
        return False  # Time slot is already booked

    return True  # Slot is available


def get_doctor_weekly_appointments(doctor_id):
    current_date = datetime.utcnow()
    end_date = current_date + timedelta(days=7)

    weekly_bookings_raw = Appointments.query.filter(
        Appointments.doctorId == doctor_id,
        Appointments.isCancel == False,
        Appointments.appointmentDate >= current_date,
        Appointments.appointmentDate < end_date
    ).all()

    weekly_bookings = []
    for appt in weekly_bookings_raw:
        data = appt.to_dict()
        data.pop("doctor", None)
        data.pop("patient", None)
        weekly_bookings.append(data)

    return weekly_bookings
