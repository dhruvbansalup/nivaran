from marshmallow_mongoengine import ModelSchema
from ..models import User

class UserSchema(ModelSchema):
    class Meta:
        model = User
        load_instance=True

# instance for single user
user_schema = UserSchema()
# nstance for multiple users
users_schema = UserSchema(many=True)