"""
Processing routes for image upload and filter application
"""

from flask import Blueprint, render_template, request, jsonify, current_app, send_file
from werkzeug.utils import secure_filename
from PIL import Image as PILImage
import os
import tempfile

from app.services.image_processor import ImageProcessor
from app.services.file_manager import FileManager
from app.models.image import Image
from app.extensions import db
from app.utils.validators import (
    validate_filter_type, validate_brightness_contrast_factor,
    validate_blur_radius, validate_sharpen_factor, ValidationError
)

processing_bp = Blueprint('processing', __name__)

# Initialize services lazily to avoid circular imports
def get_file_manager():
    from app.services.file_manager import FileManager
    return FileManager()

def get_image_processor():
    from app.services.image_processor import ImageProcessor
    return ImageProcessor()

def resolve_image_path(image_path):
    """
    Resolve and validate image path with security checks

    Args:
        image_path: Relative path from frontend (e.g., 'static/uploads/2025-11-10/file.jpg')

    Returns:
        tuple: (full_path, error_message)
    """
    try:
        # Input validation
        if not image_path or not isinstance(image_path, str):
            return None, "Invalid image path"

        # Security check: prevent path traversal
        if '..' in image_path or image_path.startswith('/'):
            return None, "Invalid path format"

        # Expected patterns
        if not (image_path.startswith('static/uploads/') or image_path.startswith('static/processed/')):
            return None, "Path must be within static directories"

        # Construct and normalize full path (use project root, not app root)
        project_root = os.path.dirname(current_app.root_path)
        full_path = os.path.normpath(os.path.join(project_root, image_path.lstrip('/')))

        # Security validation: ensure resolved path is within expected directories
        expected_base = os.path.normpath(os.path.join(project_root, 'static'))
        if not os.path.commonpath([full_path, expected_base]) == expected_base:
            current_app.logger.warning(f"Potential path traversal attempt: {image_path} -> {full_path}")
            return None, "Access denied"

        # Final existence check
        if not os.path.exists(full_path):
            current_app.logger.error(f"File not found: {full_path} (from: {image_path})")
            return None, f"File not found: {os.path.basename(image_path)}"

        current_app.logger.debug(f"Path resolved successfully: {image_path} -> {full_path}")
        return full_path, None

    except Exception as e:
        current_app.logger.error(f"Path resolution error for {image_path}: {str(e)}")
        return None, f"Path resolution failed: {str(e)}"

@processing_bp.route('/')
def processing():
    """Image processing page route"""
    return render_template('processing.html')

@processing_bp.route('/upload', methods=['POST'])
def upload_image():
    """Handle image upload"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file selected'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400

        # Save uploaded file
        file_manager = get_file_manager()
        image_processor = get_image_processor()
        file_info = file_manager.save_uploaded_file(file)

        if file_info['success']:
            # Get image info
            image_info = file_manager.get_image_info(file_info['file_path'])

            return jsonify({
                'success': True,
                'file_info': {
                    'original_filename': file_info['original_filename'],
                    'unique_filename': file_info['unique_filename'],
                    'relative_path': file_info['relative_path'],
                    'file_size': file_info['file_size'],
                    'image_info': image_info
                }
            })
        else:
            return jsonify({'success': False, 'error': 'Failed to save file'}), 500

    except ValidationError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        current_app.logger.error(f"Upload error: {str(e)}")
        return jsonify({'success': False, 'error': 'Upload failed. Please try again.'}), 500

@processing_bp.route('/apply_filter', methods=['POST'])
def apply_filter():
    """Apply filter to uploaded image"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400

        # Validate required fields
        image_path = data.get('image_path')
        filter_type = data.get('filter_type')

        if not image_path or not filter_type:
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400

        # Simple validation - check filter type exists
        available_filters = ['grayscale', 'blur', 'sharpen', 'edge_detection', 'brightness', 'contrast', 'sepia', 'invert']
        if filter_type not in available_filters:
            return jsonify({'success': False, 'error': 'Invalid filter type'}), 400

        # Use default parameters for all filters (simplified approach)
        default_params = {
            'blur': {'radius': 2.0},
            'sharpen': {'factor': 1.5},
            'brightness': {'factor': 1.2},
            'contrast': {'factor': 1.5}
        }
        filter_params = default_params.get(filter_type, {})

        # Resolve and validate image path with security checks
        full_path, path_error = resolve_image_path(image_path)
        if path_error:
            return jsonify({'success': False, 'error': path_error}), 404

        # Open and process image
        image_processor = get_image_processor()
        with PILImage.open(full_path) as img:
            # Resize if too large
            processed_img = image_processor.resize_image(img)

            # Apply filter
            filtered_img = image_processor.apply_filter(processed_img, filter_type, **filter_params)

        # Save processed image
        original_filename = os.path.basename(image_path)
        file_manager = get_file_manager()
        processed_info = file_manager.save_processed_image(
            filtered_img, original_filename, filter_type
        )

        if processed_info['success']:
            # Save to database
            image_record = Image(
                original_name=original_filename,
                processed_name=processed_info['processed_filename'],
                filter_type=filter_type,
                file_size=processed_info['file_size']
            )
            db.session.add(image_record)
            db.session.commit()

            return jsonify({
                'success': True,
                'processed_info': {
                    'processed_filename': processed_info['processed_filename'],
                    'relative_path': processed_info['relative_path'],
                    'filter_type': processed_info['filter_type'],
                    'file_size': processed_info['file_size'],
                    'image_id': image_record.id
                }
            })
        else:
            return jsonify({'success': False, 'error': 'Failed to save processed image'}), 500

    except ValidationError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        # Enhanced error logging with context
        current_app.logger.error(f"Filter application error: {str(e)}", extra={
            'filter_type': filter_type,
            'image_path': image_path,
            'full_path': full_path if 'full_path' in locals() else 'N/A',
            'filter_params': filter_params
        })
        return jsonify({
            'success': False,
            'error': 'Filter application failed. Please try again.',
            'details': str(e) if current_app.debug else None
        }), 500

@processing_bp.route('/filters')
def get_available_filters():
    """Get list of available filters"""
    try:
        image_processor = get_image_processor()
        filters = image_processor.get_available_filters()
        return jsonify({'success': True, 'filters': filters})
    except Exception as e:
        current_app.logger.error(f"Error getting filters: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to get filters'}), 500

@processing_bp.route('/preview', methods=['POST'])
def preview_filter():
    """Generate filter preview (without saving)"""
    try:
        data = request.get_json()

        if not data or 'image_path' not in data or 'filter_type' not in data:
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400

        image_path = data['image_path']
        filter_type = data['filter_type']

        # Simple validation - check filter type exists
        available_filters = ['grayscale', 'blur', 'sharpen', 'edge_detection', 'brightness', 'contrast', 'sepia', 'invert']
        if filter_type not in available_filters:
            return jsonify({'success': False, 'error': 'Invalid filter type'}), 400

        # Use default parameters for all filters (simplified approach)
        default_params = {
            'blur': {'radius': 2.0},
            'sharpen': {'factor': 1.5},
            'brightness': {'factor': 1.2},
            'contrast': {'factor': 1.5}
        }
        filter_params = default_params.get(filter_type, {})

        # Resolve and validate image path with security checks
        full_path, path_error = resolve_image_path(image_path)
        if path_error:
            return jsonify({'success': False, 'error': path_error}), 404

        # Open and process image
        image_processor = get_image_processor()
        with PILImage.open(full_path) as img:
            # Resize for preview (smaller for faster processing)
            preview_img = image_processor.resize_image(img, max_size=800)
            filtered_preview = image_processor.apply_filter(preview_img, filter_type, **filter_params)

        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
            filtered_preview.save(tmp_file.name, 'JPEG', quality=75)
            temp_path = tmp_file.name

        # Convert to base64 for JSON response
        import base64
        with open(temp_path, 'rb') as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')

        # Clean up temp file
        os.unlink(temp_path)

        return jsonify({
            'success': True,
            'preview_data': f'data:image/jpeg;base64,{image_data}'
        })

    except ValidationError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        # Enhanced error logging with context
        current_app.logger.error(f"Preview generation error: {str(e)}", extra={
            'filter_type': filter_type,
            'image_path': image_path,
            'full_path': full_path if 'full_path' in locals() else 'N/A',
            'filter_params': filter_params
        })
        return jsonify({
            'success': False,
            'error': 'Preview generation failed.',
            'details': str(e) if current_app.debug else None
        }), 500