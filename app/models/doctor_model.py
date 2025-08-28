# app/models/doctor_model.py
from app.database import db
from datetime import datetime
from sqlalchemy import Enum
from app.models.enum import Specialty

class Doctors(db.Model):
    __tablename__ = 'doctors'

    id = db.Column(db.Integer, primary_key=True)
    userId = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    specialty = db.Column(Enum(Specialty), nullable=False)
    degree = db.Column(db.String(100), nullable=False)
    experience = db.Column(db.Integer)
    fee = db.Column(db.Integer)
    about = db.Column(db.Text)
    isActive = db.Column(db.Boolean, default=True)
    addresses = db.Column(db.JSON)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    updatedAt = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    appointments = db.relationship('Appointments', back_populates='doctor', lazy=True)
    schedules = db.relationship('DoctorSchedules', back_populates='doctor', lazy=True)
    profile = db.relationship('Users', back_populates='doctor', lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "userId": self.userId,
            "specialty": self.specialty,
            "degree": self.degree,
            "experience": self.experience,
            "fee": self.fee,
            "about": self.about,
            "isActive": self.isActive,
            'name': self.profile.name,
            'email': self.profile.email,
            'profileImage': self.profile.profileImage,
            'profileColor': self.profile.profileColor,
            'gender': self.profile.gender,
            "addresses": self.addresses,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt
        }
