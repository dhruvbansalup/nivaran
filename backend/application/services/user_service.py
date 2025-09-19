from ..models import User

def get_users(id=None):
    if id:
        return User.objects(id=id).first()
    else:
        return list(User.objects())

def create_user(name,email):
    user=User(name=name, email=email)
    user.save()
    return user

