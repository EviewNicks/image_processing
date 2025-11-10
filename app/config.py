import os
from datetime import timedelta

class Config:
    """Base configuration class for Flask application"""

    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # Database - Simple SQLite setup for local development
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///images.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File Upload Configuration - Fixed paths for proper resolution
    basedir = os.path.dirname(os.path.dirname(__file__))
    UPLOAD_FOLDER = os.path.join(basedir, 'static', 'uploads')
    PROCESSED_FOLDER = os.path.join(basedir, 'static', 'processed')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'gif'}

    # Application settings
    DEBUG = True
    TESTING = False

    @property
    def UPLOAD_FOLDER_RELATIVE(self):
        """Get relative path for frontend use"""
        return 'static/uploads'

    @property
    def PROCESSED_FOLDER_RELATIVE(self):
        """Get relative path for frontend use"""
        return 'static/processed'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY')

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}