from flask import Flask
from .user_api import user_api

def register_blueprints(app:Flask):
    """Register all API blueprints"""

    app.register_blueprint(user_api,url_prefix="/user")



__all__=["register_blueprints"]