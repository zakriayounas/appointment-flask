# app/models/appointment_model.py
from app.database import db
from datetime import datetime


class Appointments(db.Model):
    __tablename__ = 'appointments'

    id = db.Column(db.Integer, primary_key=True)
    appointmentDate = db.Column(db.DateTime, nullable=False)
    patientId = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    doctorId = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    isCancel = db.Column(db.Boolean, default=False)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    updatedAt = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
   
    transaction = db.relationship('Transaction', back_populates='appointment', uselist=False)
    patient = db.relationship('Users', back_populates='appointments')
    doctor = db.relationship('Doctors', back_populates='appointments')

    
    def to_dict(self, include_transaction=True):
        return {
            'id': self.id,
            'appointmentDate': self.appointmentDate,
            'patientId': self.patientId,
            'doctorId': self.doctorId,
            'isCancel': self.isCancel,
            'patient': self.patient.to_dict() if self.patient else None,
            'doctor': self.doctor.to_dict() if self.doctor else None,
            'transaction': self.transaction.to_dict(include_appointment=False) if self.transaction and include_transaction else None,
            'createdAt': self.createdAt,
            'updatedAt': self.updatedAt
        }