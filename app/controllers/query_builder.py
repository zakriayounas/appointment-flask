# /query_builder.py
from sqlalchemy import  asc, desc
from sqlalchemy.orm import aliased
from app.models import Users, Doctors , Appointments
from app.database import db
def build_user_query(args, role=None, query=None, user_alias=None):
    search_name = args.get('name')
    sort_by = args.get('sort_by')
    gender_param = args.get("gender")

    # Fresh query if not passed (used for Patients)
    if not query:
        query = Users.query
        if role:
            query = query.filter_by(role=role)
        user_alias = Users  # use Users model directly

    else:
        # For doctor queries: role filtering on user_alias
        if role:
            query = query.filter(user_alias.role == role)

    if search_name:
        query = query.filter(user_alias.name.ilike(f'%{search_name}%'))

    if gender_param:
        gender_list = [g.strip().upper() for g in gender_param.split(',')]
        query = query.filter(user_alias.gender.in_(gender_list))

    if sort_by:
        if sort_by.lower() == 'asc':
            query = query.order_by(asc(user_alias.createdAt))
        elif sort_by.lower() == 'desc':
            query = query.order_by(desc(user_alias.createdAt))
        elif sort_by.lower() == 'alphabetical':
            query = query.order_by(asc(user_alias.name))
    else:
        query = query.order_by(desc(user_alias.createdAt))

    return query



def build_doctor_query(args):
    user_alias = aliased(Users)
    query = db.session.query(Doctors, user_alias).join(user_alias, Doctors.userId == user_alias.id)

    # Apply user-based filters (name, gender, role, sorting)
    query = build_user_query(args, role='DOCTOR', query=query, user_alias=user_alias)

    # Filter by specialties from Doctors table
    specialty_param = args.get('specialties')
    if specialty_param:
        specialty_list = [s.strip() for s in specialty_param.split(',')]
        query = query.filter(Doctors.specialty.in_(specialty_list))

    return query


def paginate_query(query, args):
    page = args.get('page', 1, type=int)
    per_page = args.get('per_page', 15, type=int)

    paginated_query = query.paginate(page=page, per_page=per_page, error_out=False)

    return {
        "items": paginated_query.items,
        "total": paginated_query.total,
        "page": paginated_query.page,
        "per_page": paginated_query.per_page,
        "pages": paginated_query.pages
    }


def build_appointment_query(args, userId, role):
    query = Appointments.query

    # Role-based filtering
    if role == "PATIENT":
        query = query.filter_by(patientId=userId)
    elif role == "DOCTOR":
        query = query.filter_by(doctorId=userId)

    # Optional filter by comma-separated doctor/patient IDs
    doctor_ids = args.get("doctors")
    patient_ids = args.get("patients")

    if doctor_ids:
        doctor_id_list = [int(d.strip()) for d in doctor_ids.split(',') if d.strip().isdigit()]
        query = query.filter(Appointments.doctorId.in_(doctor_id_list))

    if patient_ids:
        patient_id_list = [int(p.strip()) for p in patient_ids.split(',') if p.strip().isdigit()]
        query = query.filter(Appointments.patientId.in_(patient_id_list))

    # Sorting
    sort_field = args.get("sort_by", "createdAt")  # createdAt is default
    sort_order = args.get("order", "desc").lower()  # asc or desc

    # Validate field
    if sort_field not in ["createdAt", "appointmentDate"]:
        raise ValueError("Invalid sort_by parameter. Must be 'createdAt' or 'appointmentDate'.")

    sort_column = getattr(Appointments, sort_field)

    if sort_order == "asc":
        query = query.order_by(asc(sort_column))
    else:
        query = query.order_by(desc(sort_column))

    return query
