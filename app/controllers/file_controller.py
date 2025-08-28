import cloudinary
import cloudinary.uploader
from flask import current_app

def configure_cloudinary():
    cloudinary.config( 
        cloud_name=current_app.config['CLOUDINARY_CLOUD_NAME'], 
        api_key=current_app.config['CLOUDINARY_API_KEY'], 
        api_secret=current_app.config['CLOUDINARY_API_SECRET'],
        secure=True
    )

def upload_profile_picture(image_file):
    try:
        configure_cloudinary()  # Ensure config inside app context
        result = cloudinary.uploader.upload(
            image_file,
            folder="appointment_app",
            overwrite=True,
            resource_type="image"
        )
        return {"success": True, "url": result["secure_url"], "public_id": result["public_id"]}
    except Exception as e:
        return {"success": False, "message": str(e)}

def delete_profile_picture(public_id):
    try:
        configure_cloudinary()  # Ensure config inside app context
        result = cloudinary.uploader.destroy(public_id, resource_type="image")
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "message": str(e)}
