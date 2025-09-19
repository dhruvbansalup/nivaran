from dotenv import load_dotenv
import os

load_dotenv()

class FlaskConfig():
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'default_secret_key')
    
class MongoEngineConfig():
        DB="nivaran_db"
        HOST= os.getenv('MONGO_HOST', default='localhost')
        PORT= int(os.getenv('MONGO_PORT', default=27017))
        USERNAME= os.getenv('MONGO_USERNAME', default="admin")
        PASSWORD= os.getenv('MONGO_PASSWORD', default="admin")
        AUTH_SOURCE=os.getenv('MONGO_AUTH', default="admin")