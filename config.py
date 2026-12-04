import os

APP_NAME = "NoteScribe AI"

APP_TAGLINE = "Your handwriting, beautifully organised."

OLLAMA_MODEL = "qwen2.5vl:3b"

OLLAMA_HOST = "http://localhost:11434"

UPLOAD_FOLDER = "uploads"

OUTPUT_FOLDER = "converted_notes"

DATABASE_PATH = "database/notes.db"

MAX_IMAGE_SIZE = 1280

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs("database", exist_ok=True)