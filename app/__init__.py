from flask import Flask
from app.config import Config
from app.extensions import db, migrate
import os

def create_app(config_class=Config):
    """Application factory pattern for Flask app initialization"""
    # Set correct template and static folder paths
    template_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates')
    static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')

    app = Flask(__name__,
                 template_folder=template_dir,
                 static_folder=static_dir)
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