from flask import Flask, jsonify
import mongoengine as me

from .config import FlaskConfig, MongoEngineConfig
from .api import register_blueprints

def create_app():
    app = Flask(__name__)
    app.config.from_object(FlaskConfig)

    me.connect(
        db=MongoEngineConfig.DB,
        host=MongoEngineConfig.HOST,
        port=MongoEngineConfig.PORT,
        username=MongoEngineConfig.USERNAME,
        password=MongoEngineConfig.PASSWORD,
        authentication_source=MongoEngineConfig.AUTH_SOURCE
    )

    register_blueprints(app)

    @app.route('/')
    def home():
        return jsonify({
            'service': 'backend',
            'status': 'running'
        })

    @app.route('/routes')
    def list_routes():
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append({
                'endpoint': rule.endpoint,
                'methods': list(rule.methods),
                'url': str(rule)
            })
        return jsonify(routes)
    
    return app