---

# 🩺 Flask Medical Appointment App

This is a Flask backend for managing medical appointments, user profiles, and Stripe payments.

## 🔧 Features

* User roles: Admin, Doctor, Patient
* Appointment booking
* Stripe payment integration
* Transaction history
* Profile view & update with image upload
* Role-based access using decorators

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up environment variables in `.env`

```
JWT_SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///db.sqlite3
STRIPE_SECRET_KEY=your_stripe_secret
STRIPE_WEBHOOK_SECRET=your_webhook_secret
APP_NAME=Medify
FRONTEND_URL=http://localhost:3000
CLOUDINARY_CLOUD_NAME=your_CLOUDINARY_CLOUD_NAME
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
CORS_ORIGINS=*

```

### 3. Run the app

```bash
python main.py
```

## 📄 API Endpoints

* /api/auth/\*
* /api/appointments/\*
* /api/transactions/\*
* /api/profile/\*
* /api/patients/\*
* /api/doctors/\*

---

## ✅ Requirements

Generate with:

```bash
pip freeze > requirements.txt
```

## 👤 Author

This project was built for learning and deployment purposes.

---
