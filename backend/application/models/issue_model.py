from mongoengine import *
from datetime import datetime

class Issue(Document):
    title=StringField(required=True)
    category=StringField(required=True)
    sub_category=StringField(required=True)
    priority=StringField(choices=['low', 'medium', 'high', 'critical'], default='low')
    severity=IntField(min_value=1, max_value=5, default=1)
    address=StringField(required=True)
    coordinates=PointField(required=True)
    image_url=URLField()
    video_url=URLField()
    status=StringField(choices=['submitted', 'acknowledged', 'inprogress', 'resolved'], default='submitted')
    upvotes=IntField(default=0)
    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)

    user_id=ReferenceField('User') # each issue references one user
    assigned_dept=ReferenceField('Department') # each issue refrences one department
    assigned_official=ReferenceField('User') # each issue refrences one official in user

    meta = {
        'collection': 'issues',
        'indexes': [
            {'fields': ['coordinates'], 'type': '2dsphere'}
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


