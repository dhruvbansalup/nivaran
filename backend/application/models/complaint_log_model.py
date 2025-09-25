from mongoengine import *

class ComplaintLog(Document):
    issue = ReferenceField(Issue, required=True)
    officer = ReferenceField(User, required=True)
    time=DateTimeField(required=True)
    action_type = EnumField(choices=[
        "status_update",
        "field_verification",
        "media_upload",
        "note_added",
        "escalation",
        "reassignment"
    ])
    description = StringField()
    attachments = ListField(StringField())  # file URLs
    location = PointField()  # officer GPS location (optional)
    created_at = DateTimeField(default=datetime.datetime.utcnow)