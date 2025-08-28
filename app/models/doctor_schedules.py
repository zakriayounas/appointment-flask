# app/models/doctor_schedules.py
from app.database import db
from sqlalchemy import Enum
from app.models.enum import DayOfWeek

class DoctorSchedules(db.Model):
    __tablename__ = 'doctor_schedules'

    scheduleId = db.Column(db.Integer, primary_key=True)
    doctorId = db.Column(db.Integer, db.ForeignKey('doctors.id', ondelete='CASCADE'), nullable=False)
    day = db.Column(Enum(DayOfWeek), nullable=False)
    duration = db.Column(db.Integer, default=30)
    startTime = db.Column(db.String(10), nullable=False)
    endTime = db.Column(db.String(10), nullable=False)
    doctor = db.relationship('Doctors', back_populates='schedules', lazy=True)

