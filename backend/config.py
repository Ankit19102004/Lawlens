import os
import ast
from dotenv import load_dotenv


# Load environment variables from backend/.env
BASE_DIR = os.path.dirname(__file__)
load_dotenv(os.path.join(BASE_DIR, '.env'))


def _get_bool(name, default=False):
    value = os.getenv(name)
    if value is None:
        return default
    return str(value).strip().lower() in ('1', 'true', 'yes', 'on')


def _get_int(name, default_value):
    try:
        return int(os.getenv(name, default_value))
    except Exception:
        return default_value


# Core settings
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-pro')
DEBUG = _get_bool('DEBUG', True)
SECRET_KEY = os.getenv('SECRET_KEY', 'change-me')


# File handling
MAX_CONTENT_LENGTH = _get_int('MAX_CONTENT_LENGTH', 16 * 1024 * 1024)  # 16MB default
UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', os.path.join(BASE_DIR, '..', 'temp'))


# Allowed extensions parsing from string or list
_raw_allowed = os.getenv('ALLOWED_EXTENSIONS', "pdf,txt,docx")
try:
    if _raw_allowed.strip().startswith('['):
        ALLOWED_EXTENSIONS = set(ast.literal_eval(_raw_allowed))
    else:
        ALLOWED_EXTENSIONS = set([ext.strip().lower() for ext in _raw_allowed.split(',') if ext.strip()])
except Exception:
    ALLOWED_EXTENSIONS = {'pdf', 'txt'}

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Cloud API Configuration
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', 'AIzaSyAHRvWOhTUliKuarYkQbmYTVlsnv-FxNys')

# Flask Configuration
SECRET_KEY = os.getenv('SECRET_KEY', 'b1ce3f53e0ef70564b4b8fa8a4aad34de21987f151bca587867f83e3c9ce5aea')
DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'

# CORS Configuration
CORS_ORIGINS = [
    "http://localhost:3000",  # React development server
    "http://localhost:8080",  # Vue development server
    "http://localhost:4200",  # Angular development server
    "http://127.0.0.1:5500",  # Live Server
    "http://localhost:5500",  # Live Server alternative
    "http://127.0.0.1:3000",  # React alternative
]

# File Upload Configuration
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx'}

# AI Model Configuration
MODEL_NAME = 'gemini-2.5-flash'
MAX_TOKENS = 4000
TEMPERATURE = 0.3
