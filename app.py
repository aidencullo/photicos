from flask import Flask, send_file
import os

app = Flask(__name__)

# Default photo path - can be configured via environment variable
PHOTO_PATH = os.environ.get('PHOTO_PATH', 'photo.jpg')

@app.route('/')
def serve_photo():
    """Serve the photo at the root endpoint"""
    if not os.path.exists(PHOTO_PATH):
        return f"Photo not found at {PHOTO_PATH}", 404
    
    return send_file(PHOTO_PATH, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
