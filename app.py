from flask import Flask, send_file
import os

app = Flask(__name__)

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Default photo path - can be configured via environment variable
# If relative path is provided, make it relative to the script directory
photo_path = os.environ.get('PHOTO_PATH', 'photo.jpg')
if not os.path.isabs(photo_path):
    PHOTO_PATH = os.path.join(BASE_DIR, photo_path)
else:
    PHOTO_PATH = photo_path

@app.route('/')
def serve_photo():
    """Serve the photo at the root endpoint"""
    if not os.path.exists(PHOTO_PATH):
        return f"Photo not found at {PHOTO_PATH}", 404
    
    return send_file(PHOTO_PATH, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
