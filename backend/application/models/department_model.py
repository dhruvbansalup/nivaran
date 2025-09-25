from mongoengine import *

class Department(Document):
    name = StringField(required=True)
    jurisdiction = PolygonField()  # GeoJSON polygon
    contact_email = EmailField()
    contact_phone = StringField()
    sla_days = IntField(default=7)
    upper_department = ReferenceField('self')
    