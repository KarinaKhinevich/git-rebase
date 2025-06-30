import os

# Configuration loaded from environment variables
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://user:YOUR_PASSWORD@localhost/YOUR_DB')
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-here')
DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'
