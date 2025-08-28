from flask import request, jsonify , g 
from app.models import Users 
from app.decorators.auth_required import auth_required
from .file_controller import delete_profile_picture  , upload_profile_picture
from app.database import db  # Assuming you're using SQLAlchemy
from datetime import datetime


@auth_required
def view_profile():
    userId = g.current_user.get("userId")
    user = Users.query.filter_by(id=userId).first()

    if not user:
        return jsonify({"success": False, "message": "User not found"}), 404

    return jsonify({
        "success": True,
        "profile": user.to_dict()  # Assumes you have a to_dict() method on Users
    }), 200



@auth_required
def update_profile():
    userId = g.current_user.get("userId")
    data = request.form

    name = data.get('name')
    dateOfBirth = data.get("dateOfBirth")
    gender = data.get("gender")
    image_file = request.files.get("profileImage")

    user = Users.query.filter_by(id=userId).first()

    if not user:
        return jsonify({"success": False, "message": "User not found"}), 404

    # Update fields if provided
    if name:
        user.name = name
    if dateOfBirth:
     try:
        user.dateOfBirth = datetime.strptime(dateOfBirth, "%Y-%m-%d").date()
     except ValueError:
        return jsonify({"success": False, "message": "Invalid date format. Use YYYY-MM-DD"}), 400

    if gender:
        user.gender = gender

    # Handle profile image upload
    if image_file:
        if user.profilePublicId:
            delete_profile_picture(user.profilePublicId)

        upload_result = upload_profile_picture(image_file)
        if upload_result.get("success"):
            user.profileImage = upload_result["url"]
            user.profilePublicId = upload_result["public_id"]
        else:
            return jsonify({
                "success": False,
                "message": upload_result.get("message", "Image upload failed")
            }), 400

    try:
        db.session.commit()
        return jsonify({
            "success": True,
            "message": "Profile updated successfully",
            "profile": user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        print("Error updating profile:", e)
        return jsonify({"success": False, "message": "Internal server error"}), 500
