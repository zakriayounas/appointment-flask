# app/controllers/doctor_controller.py
from flask import request, jsonify, g
from app.decorators.auth_required import auth_required
from app.models import Appointments
from app.database import db
from .controller_utils import check_doctor_exists, check_doctor_appointment_availability 
from .query_builder import build_appointment_query, paginate_query  

@auth_required
def create_appointment():
    data = request.get_json()
    appointmentDate = data.get("appointmentDate")
    doctorId = data.get("doctorId") 
    patientId = g.current_user.get("userId")  # Get from token

    doctor, error = check_doctor_exists(doctorId)
    if error:
        return jsonify({"success": False, "message": error}), 400

    if not doctor.isActive:
        return jsonify({"success": False, "message": "Doctor is not available"}), 400

    appointment_available = check_doctor_appointment_availability(doctorId, appointmentDate)
    if not appointment_available:
        return jsonify({"success": False, "message": "Doctor is not available at this time"}), 400

    new_appointment = Appointments(
        doctorId=doctorId,
        patientId=patientId,
        appointmentDate=appointmentDate
    )

    db.session.add(new_appointment)
    db.session.commit()
    data = new_appointment.to_dict()
    data.pop("patient", None)  # remove patient info if exists
    return jsonify({
        "success": True,
        "message": "Appointment created successfully",
        "appointment": data
    }), 201


@auth_required
def cancel_appointment(appointment_id):
    appointment = Appointments.query.filter_by(id=appointment_id).first()
    if not appointment:
        return jsonify({"success": False, "message": "Appointment not found"}), 404
    appointment.isCancel = True
    db.session.commit()
    data = appointment.to_dict()
    data.pop("patient", None)
    return jsonify({
        "success": True,
        "message": "Appointment updated successfully",
        "appointment": data
    }), 200


@auth_required
def view_appointment_details(appointment_id):
    appointment = Appointments.query.filter_by(id=appointment_id).first()
    if not appointment:
        return jsonify({"success": False, "message": "Appointment not found"}), 404

    return jsonify({
        "success": True,
        "appointment": appointment.to_dict()
    }), 200



@auth_required
def fetch_appointments():
    userId = g.current_user.get("userId")
    user_role = g.current_user.get("role")

    query = build_appointment_query(request.args, userId, user_role)
    pagination = paginate_query(query, request.args)
    appointment_data = []
    for appointment in pagination["items"]:
        data = appointment.to_dict()

        if user_role == "PATIENT":
            data.pop("patient", None)  # remove patient info if exists
        elif user_role == "DOCTOR":
            data.pop("doctor", None)  # remove doctor info if exists

        appointment_data.append(data)

    return jsonify({
        "success": True,
        "appointments": appointment_data,
        "pagination": {
            "total": pagination["total"],
            "page": pagination["page"],
            "per_page": pagination["per_page"],
            "pages": pagination["pages"]
        }
    }), 200
