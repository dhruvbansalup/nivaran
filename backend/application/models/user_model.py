from mongoengine import *

class User(Document):
    name=StringField(required=True)
    email=EmailField(required=True, unique=True)

    meta = {
        'collection': 'users',
    }
