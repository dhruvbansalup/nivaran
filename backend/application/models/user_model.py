from mongoengine import *

class User(Document):
    name=StringField(required=True)
    email=EmailField(required=True, unique=True)
    role=StringField(choices=['citizen', 'official', 'admin'], default='citizen') # official, admin
    language=StringField(required=True, default='eng')
    status=StringField(choices=['active', 'inactive'], default='active') #inactive
    email_verified=BooleanField(default=False) # True
    reputation=IntField(min_value=0, max_value=5, default=0)
    address=StringField(required=True)
    pin=StringField(required=True)
    coordinates=PointField(required=True)
    created_at=DateTimeField(default=datetime.now())
    updated_at=DateTimeField(default=datetime.now())

    meta = {
        'collection': 'users',
        'indexes' : [
            'email',
            'pin',
            {'fields': ['coordinates'], 'type': '2dsphere'}
        ]
    }
<<<<<<< HEAD

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "email": self.email,
            "language":self.language,
            "status": self.status,
            "reputation": self.reputation,
            "address": self.address,
            "pin": self.pin,
            "coordinates": self.coordinates,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
=======
>>>>>>> origin/main
