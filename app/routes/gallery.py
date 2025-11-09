"""
Gallery routes for displaying processed images
"""

from flask import Blueprint, render_template
from app.models import Image

gallery_bp = Blueprint('gallery', __name__)

@gallery_bp.route('/')
def gallery():
    """Gallery page displaying all processed images"""
    images = Image.get_all_images()
    return render_template('gallery.html', images=images)

@gallery_bp.route('/image/<int:image_id>')
def view_image(image_id):
    """View single processed image details"""
    image = Image.get_by_id(image_id)
    return render_template('image_detail.html', image=image)