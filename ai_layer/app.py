import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'service': 'ai_layer',
        'status': 'running'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'ai_layer'})

if __name__ == '__main__':
    port = int(os.getenv('API_PORT', 8000))
    debug = os.getenv('FLASK_DEBUG', '1').lower() in ['true', '1', 'yes']
    app.run(debug=debug, host='0.0.0.0', port=port)