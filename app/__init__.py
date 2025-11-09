from flask import Flask
from app.config import Config
from app.extensions import db, migrate

def create_app(config_class=Config):
    """Application factory pattern for Flask app initialization"""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.processing import processing_bp
    from app.routes.gallery import gallery_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(processing_bp, url_prefix='/process')
    app.register_blueprint(gallery_bp, url_prefix='/gallery')

    return app