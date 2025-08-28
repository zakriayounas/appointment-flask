from flask import request, jsonify, g, current_app
from app.decorators.auth_required import auth_required
from .query_builder import paginate_query
from app.models import Transaction, Appointments  , Doctors
from app.database import db  # Assuming you're using SQLAlchemy
import stripe
from sqlalchemy import select

@auth_required
def fetch_transactions():
    userId = g.current_user.get("userId")
    role = g.current_user.get("role")

    query = Transaction.query

    if role == "PATIENT":
        query = query.filter(Transaction.userId == userId)

    elif role == "DOCTOR":
        doctor = Doctors.query.filter_by(userId=userId).first()
        if not doctor:
               return jsonify({"success": False, "message": "Doctor not found"}), 404

        appointment_ids_subquery = (
            select(Appointments.id)
            .where(Appointments.doctorId == doctor.id)
            .scalar_subquery()  # ✅ This line is critical
        )
        query = query.filter(Transaction.appointmentId.in_(appointment_ids_subquery))

    pagination = paginate_query(query, request.args)

    return jsonify({
        "success": True,
        "transactions": [t.to_dict() for t in pagination["items"]],
        "pagination": {
            "total": pagination["total"],
            "page": pagination["page"],
            "per_page": pagination["per_page"],
            "pages": pagination["pages"]
        }
    }), 200

@auth_required
def create_checkout_session():
    try:
        stripe.api_key = current_app.config['STRIPE_SECRET_KEY']

        userId = g.current_user.get("userId")
        data = request.get_json()
        appointmentId = data.get("appointmentId")

        if not appointmentId:
            return jsonify({"error": "appointmentId is required."}), 400

        appointment = Appointments.query.filter_by(id=appointmentId).first()
        if not appointment:
            return jsonify({"error": "Appointment not found."}), 404

        doctor = appointment.doctor
        if not doctor:
            return jsonify({"error": "Doctor not found for this appointment."}), 404

        name = doctor.profile.name  # Assuming doctor.profile is a valid relationship
        specialty = doctor.specialty
        fee = doctor.fee

        formatted_date = appointment.appointmentDate.strftime("%A, %B %d, %Y")

        session = stripe.checkout.Session.create(
            mode="payment",
            line_items=[{
                "price_data": {
                    "currency": "usd",
                    "unit_amount": int(fee * 100),  # Stripe expects amount in cents
                    "product_data": {
                        "name": current_app.config['APP_NAME'],
                        "description": f"Consultation with Dr. {name} ({specialty}) on {formatted_date}"
                    }
                },
                "quantity": 1
            }],
            success_url=f"{current_app.config['FRONTEND_URL']}/payment-verify?appointmentId={appointmentId}",
            cancel_url=f"{current_app.config['FRONTEND_URL']}/payment-verify?cancel=true&appointmentId={appointmentId}",
            metadata={
                "userId": str(userId),
                "appointmentId": str(appointmentId)
            }
        )

        return jsonify({
            "status": 200,
            "url": session.url
        })

    except Exception as e:
        db.session.rollback()  # Optional safety
        print("Create Checkout Session Error:", e)
        return jsonify({"error": str(e)}), 500


# Stripe webhook (⚠️ Do NOT protect this with @auth_required)
def stripe_webhook():
    stripe.api_key = current_app.config['STRIPE_SECRET_KEY']
    endpoint_secret = current_app.config["STRIPE_WEBHOOK_SECRET"]

    payload = request.get_data(as_text=True)
    sig_header = request.headers.get("Stripe-Signature")

    if not sig_header:
        return jsonify({"error": "Missing Stripe-Signature header"}), 400

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    except stripe.error.SignatureVerificationError as e:
        print("Webhook signature verification failed:", str(e))
        return jsonify({"error": "Invalid signature"}), 400

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        try:
            appointmentId = int(session["metadata"]["appointmentId"])
            userId = int(session["metadata"]["userId"])
            payment_intent_id = session["payment_intent"]
            amount = session["amount_total"] / 100

            transaction = Transaction(
                appointmentId=appointmentId,
                userId=userId,
                stripe_payment_intent_id=payment_intent_id,
                amount=amount,
                status="succeeded"
            )
            db.session.add(transaction)
            db.session.commit()

        except Exception as e:
            db.session.rollback()
            print("Error saving transaction from webhook:", e)

    return jsonify({"received": True}), 200
