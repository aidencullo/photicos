# Photicos

A simple Flask server that serves a photo from the file system at the root endpoint.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Place a photo named `photo.jpg` in the project directory, or set the `PHOTO_PATH` environment variable to point to your photo.

## Running

```bash
python app.py
```

The server will start on `http://localhost:5000` and serve the photo at the root endpoint `/`.

## Configuration

Set the `PHOTO_PATH` environment variable to specify a custom photo path:

```bash
export PHOTO_PATH=/path/to/your/photo.jpg
python app.py
```
