from mongoengine import *

class User(Document):
    name=StringField(required=True)
    email=EmailField(required=True, unique=True)

    meta = {
        'collection': 'users',
    }

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "email": self.email
        }