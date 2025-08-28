from dotenv import load_dotenv
import os

load_dotenv()  # loads variables from .env into environment

class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") 
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY") 
    CLOUDINARY_API_KEY = os.environ.get("CLOUDINARY_API_KEY") 
    CLOUDINARY_CLOUD_NAME = os.environ.get("CLOUDINARY_CLOUD_NAME") 
    CLOUDINARY_API_SECRET = os.environ.get("CLOUDINARY_API_SECRET") 
    STRIPE_SECRET_KEY = os.environ.get("STRIPE_SECRET_KEY")
    STRIPE_WEBHOOK_SECRET = os.environ.get("STRIPE_WEBHOOK_SECRET")
    APP_NAME = os.environ.get("APP_NAME")
    FRONTEND_URL = os.environ.get("FRONTEND_URL")
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")