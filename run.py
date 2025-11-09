"""
Application entry point
Main script to run the Flask application
"""

import os
from app import create_app

# Create Flask application instance
app = create_app()

if __name__ == '__main__':
    # Development server configuration
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() in ['true', '1', 'yes']

    app.run(
        host='127.0.0.1',
        port=5000,
        debug=debug_mode
    )