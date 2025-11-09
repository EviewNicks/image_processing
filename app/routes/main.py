"""
Main routes for the application
Home page and basic navigation
"""

from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Home page route"""
    return render_template('index.html')

@main_bp.route('/about')
def about():
    """About page route"""
    return '<h1>Tentang Aplikasi Pengolahan Citra Digital</h1><p>Aplikasi ini dibuat menggunakan Flask framework untuk pemrosesan gambar digital.</p>'