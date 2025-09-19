from flask import Flask, jsonify
from flask_restful import Api
import mongoengine as me

from .config import FlaskConfig, MongoEngineConfig
from .api import UserResource

def create_app():
    app = Flask(__name__)
    app.config.from_object(FlaskConfig)
    
    api=Api(app)

    api.add_resource(UserResource, "/api/users/")

    me.connect(
        db=MongoEngineConfig.DB,
        host=MongoEngineConfig.HOST,
        port=MongoEngineConfig.PORT,
        username=MongoEngineConfig.USERNAME,
        password=MongoEngineConfig.PASSWORD,
        authentication_source=MongoEngineConfig.AUTH_SOURCE
    )

    
    @app.route('/')
    def home():
        return jsonify({
            'service': 'backend',
            'status': 'running'
        })

    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy', 'service': 'backend'})
    
    return app