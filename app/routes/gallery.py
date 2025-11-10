"""
Gallery routes for displaying processed images
"""

from flask import Blueprint, render_template, send_file, current_app, jsonify, request
import os
from app.models.image import Image
from app.utils.validators import validate_image_id, validate_page_number, ValidationError
from app.utils.helpers import paginate_query
from app.extensions import db

gallery_bp = Blueprint('gallery', __name__)

@gallery_bp.route('/')
def gallery():
    """Gallery page displaying all processed images with pagination"""
    try:
        # Get pagination parameters from URL or use defaults
        page = request.args.get('page', 1, type=int)
        per_page = 12

        # Validate page number
        page = validate_page_number(page)

        # Build query with ordering
        query = Image.query.order_by(Image.process_date.desc())

        # Apply pagination using helper function
        pagination = paginate_query(query, page, per_page)

        # Render template with both images and pagination data
        return render_template('gallery.html',
                             images=pagination['items'],
                             pagination=pagination)

    except ValidationError as e:
        # Handle validation errors (like invalid page number)
        current_app.logger.warning(f"Gallery validation error: {str(e)}")
        return render_template('gallery.html',
                             images=[],
                             pagination=None,
                             error=f"Invalid parameter: {str(e)}")
    except Exception as e:
        # Handle any other errors gracefully
        current_app.logger.error(f"Gallery error: {str(e)}")
        return render_template('gallery.html',
                             images=[],
                             pagination=None,
                             error=f"An error occurred: {str(e)}")

@gallery_bp.route('/image/<int:image_id>')
def view_image(image_id):
    """View single processed image details"""
    try:
        validate_image_id(image_id)
        image = Image.get_by_id(image_id)

        if not image:
            return render_template('404.html'), 404

        return render_template('image_detail.html', image=image)
    except ValidationError:
        return render_template('404.html'), 404

@gallery_bp.route('/download/<int:image_id>')
def download_image(image_id):
    """Download processed image"""
    try:
        validate_image_id(image_id)
        image = Image.get_by_id(image_id)

        if not image:
            return jsonify({'success': False, 'error': 'Image not found'}), 404

        # Construct file path
        filename = image.processed_name
        file_path = os.path.join(
            current_app.root_path,
            current_app.config['PROCESSED_FOLDER'],
            filename
        )

        if not os.path.exists(file_path):
            return jsonify({'success': False, 'error': 'File not found'}), 404

        # Generate download filename
        download_name = f"processed_{image.filter_type}_{image.original_name}"

        return send_file(
            file_path,
            as_attachment=True,
            download_name=download_name,
            mimetype='image/jpeg'
        )

    except ValidationError:
        return jsonify({'success': False, 'error': 'Invalid image ID'}), 400
    except Exception as e:
        current_app.logger.error(f"Download error: {str(e)}")
        return jsonify({'success': False, 'error': 'Download failed'}), 500

@gallery_bp.route('/api/images')
def api_images():
    """API endpoint to get images with pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 12, type=int)
        filter_type = request.args.get('filter', None)

        # Validate parameters
        page = validate_page_number(page)
        per_page = min(max(per_page, 1), 24)

        # Build query
        query = Image.query
        if filter_type:
            query = query.filter(Image.filter_type == filter_type)

        query = query.order_by(Image.process_date.desc())
        pagination = paginate_query(query, page, per_page)

        # Convert images to dict for JSON response
        images_data = []
        for image in pagination['items']:
            images_data.append({
                'id': image.id,
                'original_name': image.original_name,
                'processed_name': image.processed_name,
                'filter_type': image.filter_type,
                'process_date': image.process_date.isoformat(),
                'file_size': image.file_size,
                'image_url': f"/static/processed/{image.process_date.strftime('%Y-%m-%d')}/{image.processed_name}"
            })

        return jsonify({
            'success': True,
            'images': images_data,
            'pagination': {
                'page': pagination['page'],
                'per_page': pagination['per_page'],
                'total_items': pagination['total_items'],
                'total_pages': pagination['total_pages'],
                'has_prev': pagination['has_prev'],
                'has_next': pagination['has_next']
            }
        })

    except ValidationError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        current_app.logger.error(f"API images error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to fetch images'}), 500

@gallery_bp.route('/api/filters')
def api_filters():
    """API endpoint to get available filter types"""
    try:
        # Get distinct filter types from database
        filters = db.session.query(Image.filter_type).distinct().all()
        filter_list = [filter[0] for filter in filters]

        return jsonify({
            'success': True,
            'filters': filter_list
        })

    except Exception as e:
        current_app.logger.error(f"API filters error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to fetch filters'}), 500

@gallery_bp.route('/delete/<int:image_id>', methods=['POST'])
def delete_image(image_id):
    """Delete processed image"""
    try:
        validate_image_id(image_id)
        image = Image.get_by_id(image_id)

        if not image:
            return jsonify({'success': False, 'error': 'Image not found'}), 404

        # Delete processed file
        processed_path = os.path.join(
            current_app.root_path,
            current_app.config['PROCESSED_FOLDER'],
            image.processed_name
        )

        if os.path.exists(processed_path):
            os.remove(processed_path)

        # Delete database record
        db.session.delete(image)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Image deleted successfully'
        })

    except ValidationError:
        return jsonify({'success': False, 'error': 'Invalid image ID'}), 400
    except Exception as e:
        current_app.logger.error(f"Delete error: {str(e)}")
        db.session.rollback()
        return jsonify({'success': False, 'error': 'Delete failed'}), 500

@gallery_bp.route('/stats')
def gallery_stats():
    """Get gallery statistics"""
    try:
        total_images = Image.query.count()
        filters_stats = db.session.query(
            Image.filter_type,
            db.func.count(Image.id).label('count')
        ).group_by(Image.filter_type).all()

        stats = {
            'total_images': total_images,
            'filter_stats': [
                {'filter': stat[0], 'count': stat[1]}
                for stat in filters_stats
            ]
        }

        return jsonify({'success': True, 'stats': stats})

    except Exception as e:
        current_app.logger.error(f"Stats error: {str(e)}")
        return jsonify({'success': False, 'error': 'Failed to fetch stats'}), 500