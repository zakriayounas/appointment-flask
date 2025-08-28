from flask import request, jsonify
from .query_builder import build_user_query, paginate_query

def fetch_patients():
    query = build_user_query(request.args, role='PATIENT') 
    # Apply pagination to the query
    pagination = paginate_query(query,request.args)
    # Return paginated result
    return jsonify({
        "success": True,
        "patients": [user.to_dict() for user in pagination["items"]],  # Convert user objects to dict if necessary
        "pagination": {
        "total": pagination["total"],
        "page": pagination["page"],
        "per_page": pagination["per_page"],
        "pages": pagination["pages"]
    }
    }), 200
