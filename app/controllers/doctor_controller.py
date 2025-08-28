# app/controllers/doctor_controller.py
from flask import request, jsonify
from .query_builder import build_doctor_query, paginate_query
from .controller_utils import create_user , get_doctor_weekly_appointments
from app.models import Doctors , Users  # Assuming you have a Doctors model
from app.database import db  # Assuming you're using SQLAlchemy
from app.decorators.auth_required import role_required
from .file_controller import delete_profile_picture , upload_profile_picture
from datetime import datetime

def fetch_doctors():
    query = build_doctor_query(request.args)
    pagination = paginate_query(query, request.args)

    doctor_data = [doctor.to_dict() for doctor, _ in pagination["items"]]

    return jsonify({
        "success": True,
        "doctors": doctor_data,
        "pagination": {
            "total": pagination["total"],
            "page": pagination["page"],
            "per_page": pagination["per_page"],
            "pages": pagination["pages"]
        }
    }), 200


@role_required("ADMIN")
def create_doctor():
    data = request.form
    specialty = data.get("specialty")
    degree = data.get("degree") 
    experience = data.get("experience")
    fee = data.get("fee")
    about = data.get("about")
    isActive = data.get("isActive")
    addresses = data.get("addresses")
    
    # Create user using the helper function
    user, error = create_user(data  , role="DOCTOR")

    if error:
        return jsonify({"success": False, "message": error}), 400

    if user:
        # Convert experience and fee to integers and isActive to boolean
        payload = {
            "specialty": specialty,
            "degree": degree,
            "experience": int(experience) if experience else None,
            "fee": int(fee) if fee else None,
            "about": about,
            "isActive": bool(isActive) if isActive else False,
            "addresses": addresses,
            "userId": user.id  # Get the user ID from the successful user creation
        }

        # Save doctor info into the database (assuming Doctors model exists and is imported)
        new_doctor = Doctors(**payload)
        db.session.add(new_doctor)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Doctor created successfully",
            "doctor":  new_doctor.to_dict()
             # Include user data (user profile info)
        }), 201


@role_required("ADMIN")
def remove_doctor(doctor_id):
    doctor = Doctors.query.filter_by(id=doctor_id).first()
    if not doctor:
        return jsonify({"success": False, "message": "Doctor not found"}), 404

    user = doctor.profile  # Access the related user via relationship

    if user:
        db.session.delete(user)  # Delete the associated user

    db.session.delete(doctor)  # Delete the doctor record
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Doctor and associated user removed successfully"
    }), 200


def view_doctor_details(doctor_id):
    doctor = Doctors.query.filter_by(id=doctor_id).first()
    if not doctor:
        return jsonify({"success": False, "message": "Doctor not found"}), 404

    # Related doctors with same specialty, excluding current doctor
    related_doctors = Doctors.query.filter(
        Doctors.specialty == doctor.specialty,
        Doctors.id != doctor.id
    ).limit(6).all()


    weekly_bookings = get_doctor_weekly_appointments(doctor_id)
    return jsonify({
        "success": True,
        "doctor": doctor.to_dict(),
        "related_doctors": [d.to_dict() for d in related_doctors],
        "weeklyBookings": weekly_bookings
    }), 200


def update_doctor_details(doctor_id):
    data = request.form
    image_file = request.files.get("profileImage")  # Get image from files

    doctor = Doctors.query.filter_by(id=doctor_id).first()
    if not doctor:
        return jsonify({"success": False, "message": "Doctor not found"}), 404

    if data.get("specialty"):
        doctor.specialty = data.get("specialty")

    if data.get("degree"):
        doctor.degree = data.get("degree")

    if data.get("experience"):
        try:
            doctor.experience = int(data.get("experience"))
        except ValueError:
            return jsonify({"success": False, "message": "Invalid experience format"}), 400

    if data.get("fee"):
        try:
            doctor.fee = int(data.get("fee"))
        except ValueError:
            return jsonify({"success": False, "message": "Invalid fee format"}), 400

    if data.get("about"):
        doctor.about = data.get("about")

    if data.get("isActive") is not None:
        doctor.isActive = data.get("isActive").lower() in ['true', '1']

    if data.get("addresses"):
        try:
            doctor.addresses = data.get("addresses")
        except Exception:
            return jsonify({"success": False, "message": "Invalid addresses format"}), 400

    user = Users.query.filter_by(id=doctor.userId).first()
    print(data.get("dateOfBirth"))
    if user:
        if data.get("name"):
            user.name = data.get("name")

        if data.get("gender"):
            user.gender = data.get("gender")

        if data.get("dateOfBirth"):
            try:
                user.dateOfBirth = datetime.strptime(data.get("dateOfBirth"), "%Y-%m-%d").date()
            except ValueError:
                return jsonify({"success": False, "message": "Invalid date format. Use YYYY-MM-DD"}), 400

        if image_file:
            # Delete previous image if exists
            if user.profilePublicId:
                delete_profile_picture(user.profilePublicId)

            # Upload new image
            upload_result = upload_profile_picture(image_file)
            if upload_result["success"]:
                user.profileImage = upload_result["url"]
                user.profilePublicId = upload_result["public_id"]
            else:
                return jsonify({"success": False, "message": upload_result["message"]}), 400

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Doctor details updated successfully",
        "doctor": doctor.to_dict()
    }), 200
