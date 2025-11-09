# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Flask Image Processing App - A simple web application for digital image processing with 8 filters. Built with Flask framework using modular architecture and SQLite database.

## Development Commands

### Database Operations
```bash
# Initialize database (simple approach - no migrations)
python init_db.py

# Run the Flask application
python run.py
```

### Project Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set Flask app environment (Windows)
set FLASK_APP=run.py
```

## Architecture Overview

### Application Factory Pattern
- **Entry Point**: `run.py` creates Flask app using `create_app()` from `app/__init__.py`
- **Configuration**: Environment-based config in `app/config.py` (Development/Production/Testing)
- **Extensions**: Flask-SQLAlchemy and Flask-Migrate initialized in `app/extensions.py`

### Modular Structure
- **Blueprints**: Routes organized in separate modules (`main.py`, `processing.py`, `gallery.py`)
- **Database Models**: SQLAlchemy models in `app/models/` (currently `Image` model)
- **Services**: Business logic layer in `app/services/` (planned for image processing)
- **Utilities**: Helper functions in `app/utils/` (planned for validation)

### Database Strategy
- **Simple Approach**: Uses `db.create_all()` instead of Flask-Migrate for simplicity
- **SQLite**: Local database stored in `instance/images.db`
- **Configuration**: Database URI set to `sqlite:///images.db` in config

### Current Implementation Status
**Story 1 Complete**: Foundation & Architecture
- ✅ Flask app factory with blueprint architecture
- ✅ SQLite database setup with Image model
- ✅ Basic routes structure (8 routes registered)
- ✅ Database initialization script

**Next**: Story 2 - Core Image Processing (8 filters implementation)

### File Organization
```
/static/
  ├── uploads/      # Original uploaded images
  └── processed/    # Filter-processed images
/templates/         # Jinja2 templates
/instance/          # SQLite database location
```

### Configuration Details
- **Development**: Debug mode enabled, SQLite database
- **File Upload**: 16MB max, supports PNG/JPG/JPEG/BMP/GIF
- **Database**: SQLite with automatic table creation via `init_db.py`

## Development Notes

### Database Management
This project uses a simple database approach without migrations. To recreate database:
1. Delete `instance/images.db` if it exists
2. Run `python init_db.py`

### Flask App Context
Always use Flask app context when working with database:
```python
from app import create_app, db
app = create_app()
with app.app_context():
    # Database operations here
```

### Blueprint Architecture
Routes are organized into three blueprints:
- `main_bp`: Home and basic routes
- `processing_bp`: Image upload and processing (URL prefix: `/process`)
- `gallery_bp`: Results display (URL prefix: `/gallery`)