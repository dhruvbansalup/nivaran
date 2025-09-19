from flask import request
from flask_restful import Resource

from ..services.user_service import get_users, create_user
from ..utils import format_response
from ..schemas import *

class UserResource(Resource):
    # def get(self):
    #     users = get_users()
    #     user_list = []
    #     for u in users:
    #         user_list.append(u.to_dict())
    #     return format_response(user_list)

    def get(self):
        users=get_users()
        return format_response(users_schema.dump(users))
    def post(self):
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return format_response(None, "No JSON data provided", 400)
        
        if 'name' not in data:
            return format_response(None, "Name is required", 400)
        
        if 'email' not in data:
            return format_response(None, "Email is required", 400)

        user = create_user(**data)
        return format_response(user_schema.dump(user), "User created", 201)