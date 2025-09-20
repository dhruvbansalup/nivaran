from flask import Blueprint, request

from ..services.user_service import get_users, create_user
from ..utils import format_response
from ..schemas import user_schema,users_schema

user_api = Blueprint('user_api', __name__)

@user_api.route('/', methods=['GET'])
def get_users_route():
    users = get_users()
    return format_response(users_schema.dump(users))

@user_api.route('/', methods=['POST'])
def create_user_route():
    data = request.get_json()

    if not data:
        return format_response(None, "No JSON data provided", 400)

    if 'name' not in data:
        return format_response(None, "Name is required", 400)

    if 'email' not in data:
        return format_response(None, "Email is required", 400)

    user = create_user(**data)
    return format_response(user_schema.dump(user), "User created", 201)
