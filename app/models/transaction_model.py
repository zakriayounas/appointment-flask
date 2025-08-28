# app/models/transaction_model.py
from app.database import db
from datetime import datetime

class Transaction(db.Model):
    __tablename__ = 'transaction'

    id = db.Column(db.Integer, primary_key=True)
    appointmentId = db.Column(db.Integer, db.ForeignKey('appointments.id'))
    userId = db.Column(db.Integer, db.ForeignKey('users.id'))
    stripePaymentIntentId = db.Column(db.String(255), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50))
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    updatedAt = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    appointment = db.relationship('Appointments', back_populates='transaction', lazy=True)
    user = db.relationship('Users', back_populates='transactions', lazy=True)


    def to_dict(self, include_appointment=True):
        return {
            'id': self.id,
            'appointmentId': self.appointmentId,
            'userId': self.userId,
            'stripePaymentIntentId': self.stripePaymentIntentId,
            'amount': self.amount,
            'status': self.status,
            'appointment': self.appointment.to_dict(include_transaction=False) if self.appointment and include_appointment else None,
            'createdAt': self.createdAt,
            'updatedAt': self.updatedAt
        }