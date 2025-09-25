from mongoengine import *
from datetime import datetime

class Issue(Document):
    title=StringField(required=True)
    description = StringField()
    category=StringField(required=True)
    sub_category=StringField()

    priority=StringField(choices=['low', 'medium', 'high', 'critical'], default='low')
    severity=IntField(min_value=1, max_value=5, default=1)
    
    address=StringField(required=True)
    location = PointField()  # GeoJSON { "type": "Point", "coordinates": [lng, lat] }

    image_url=URLField()
    video_url=URLField()
    
    status = EnumField(
        choices=["pending", "in_review", "assigned", "in_progress", "resolved", "rejected"],
        default="pending"
    )
    upvotes=IntField(default=0)
    
    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)

    citizen = ReferenceField(User, required=True)
    assigned_dept=ReferenceField('Department')
    assigned_official=ReferenceField('User')

    meta = {
        'collection': 'issues',
        'indexes': [
            {'fields': ['location'], 'type': '2dsphere'}
        ]
    }

    def to_dict(self):
        return {
            "id":str(self.id),
            "title":self.title,
            "category":self.category,
            "sub_category":self.sub_category,
            "priority": self.priority,
            "severity": self.severity,
            "address":self.address,
            "coordinates":self.coordinates,
            "status":self.status,
            "created_at":self.created_at,
            "updated_at":self.updated_at,
            "upvotes":self.upvotes,
            "user_id": str(self.user_id.id),
            "assigned_dept": str(self.assigned_dept.id)if self.assigned_dept else None,
            "assigned_official": str(self.assigned_official.id),
        }


