# Flask Image Processing App

A simple web application for digital image processing built with Flask framework.

## Features

- 8 image filters (Grayscale, Blur, Sharpen, Edge Detection, Brightness, Contrast, Sepia, Invert)
- Glassmorphism UI design
- Local storage for uploaded and processed images
- SQLite database for image metadata
- Modular Flask architecture

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize database:**
   ```bash
   python init_db.py
   ```

3. **Run the application:**
   ```bash
   python run.py
   ```

4. **Open in browser:**
   Navigate to `http://127.0.0.1:5000`

## Project Structure

```
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config.py            # Configuration management
│   ├── extensions.py        # Flask extensions
│   ├── models/
│   │   └── image.py         # Database models
│   ├── routes/
│   │   ├── main.py          # Home routes
│   │   ├── processing.py    # Upload & processing
│   │   └── gallery.py       # Results display
│   ├── services/            # Business logic (planned)
│   └── utils/               # Helper functions (planned)
├── static/
│   ├── uploads/             # Original images
│   └── processed/           # Processed images
├── templates/               # Jinja2 templates
├── instance/
│   └── images.db           # SQLite database
├── init_db.py              # Database initialization
├── run.py                  # Application entry point
└── requirements.txt        # Dependencies
```

## Development

### Database Management

This project uses a simple database approach without migrations:

```bash
# Initialize/recreate database
python init_db.py

# The database will be created at instance/images.db
```

### Flask Configuration

- **Development**: Debug mode enabled
- **Database**: SQLite with automatic table creation
- **File Upload**: Max 16MB, supports PNG/JPG/JPEG/BMP/GIF
- **Upload Folders**: `static/uploads` and `static/processed`

## Technologies Used

- **Flask 2.3.3** - Web framework
- **Flask-SQLAlchemy 3.0.5** - Database ORM
- **Pillow 10.0.1** - Image processing
- **SQLite** - Local database storage

## License

This project is for educational purposes.