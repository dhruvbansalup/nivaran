import os
from application import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', '1').lower() in ['true', '1', 'yes']
    app.run(debug=debug, host='0.0.0.0', port=port)
