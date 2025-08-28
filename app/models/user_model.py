# app/models/user_model.py
from app.database import db
from datetime import datetime
from sqlalchemy import Enum
from app.models.enum import Role, Gender

class Users(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(191), unique=True, nullable=False)
    name = db.Column(db.String(255), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    profileImage = db.Column(db.String(255))
    profilePublicId = db.Column(db.String(255))
    profileColor = db.Column(db.String(20), nullable=False)
    gender = db.Column(Enum(Gender))
    role = db.Column(Enum(Role))
    dateOfBirth = db.Column(db.DateTime)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    updatedAt = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    appointments = db.relationship('Appointments', back_populates='patient', lazy=True)
    doctor = db.relationship('Doctors', back_populates='profile', lazy=True)
    transactions = db.relationship('Transaction', back_populates='user', lazy=True)

    
    # Define the to_dict method
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'profileImage': self.profileImage,
            'profilePublicId': self.profilePublicId,
            'profileColor': self.profileColor,
            'gender': self.gender,
            'role': self.role,
            'dateOfBirth': self.dateOfBirth,
            'createdAt': self.createdAt,
            'updatedAt': self.updatedAt
        }

