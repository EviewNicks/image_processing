"""
Helper Functions
Utility functions for common operations
"""

import os
import json
from datetime import datetime
from PIL import Image
import hashlib

def format_file_size(size_bytes):
    """Format file size in human-readable format"""
    if size_bytes == 0:
        return "0 B"

    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024.0 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1

    return f"{size_bytes:.1f} {size_names[i]}"

def format_datetime(dt, format_string='%Y-%m-%d %H:%M:%S'):
    """Format datetime object to string"""
    if not dt:
        return ""
    return dt.strftime(format_string)

def get_file_hash(file_path):
    """Get SHA256 hash of file"""
    hash_sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_sha256.update(chunk)
        return hash_sha256.hexdigest()
    except Exception:
        return None

def create_thumbnail(image_path, thumbnail_path, size=(300, 300)):
    """Create thumbnail from image"""
    try:
        with Image.open(image_path) as img:
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')

            # Create thumbnail maintaining aspect ratio
            img.thumbnail(size, Image.Resampling.LANCZOS)

            # Create new image with exact dimensions
            thumbnail = Image.new('RGB', size, (255, 255, 255))

            # Calculate position to center the image
            x = (size[0] - img.width) // 2
            y = (size[1] - img.height) // 2

            # Paste the resized image
            thumbnail.paste(img, (x, y))

            # Save thumbnail
            thumbnail.save(thumbnail_path, 'JPEG', quality=85, optimize=True)

            return True
    except Exception:
        return False

def get_image_exif(image_path):
    """Extract EXIF data from image"""
    try:
        with Image.open(image_path) as img:
            exif_data = img._getexif()
            if exif_data:
                return {
                    'camera_make': exif_data.get(0x010F, 'Unknown'),
                    'camera_model': exif_data.get(0x0110, 'Unknown'),
                    'datetime_original': exif_data.get(0x9003, 'Unknown'),
                    'flash_used': exif_data.get(0x9209, 'Unknown'),
                    'iso': exif_data.get(0x8827, 'Unknown'),
                    'focal_length': exif_data.get(0x920A, 'Unknown'),
                    'exposure_time': exif_data.get(0x829A, 'Unknown')
                }
    except Exception:
        pass
    return {}

def generate_unique_id():
    """Generate unique ID for operations"""
    import uuid
    return str(uuid.uuid4())[:8]

def safe_json_loads(json_string, default=None):
    """Safely load JSON string"""
    try:
        return json.loads(json_string)
    except (json.JSONDecodeError, TypeError):
        return default

def safe_json_dumps(data, indent=2):
    """Safely dump data to JSON string"""
    try:
        return json.dumps(data, indent=indent, default=str)
    except (TypeError, ValueError):
        return "{}"

def paginate_query(query, page, per_page=12):
    """
    Paginate a query

    Args:
        query: SQLAlchemy query object
        page: Page number (1-based)
        per_page: Items per page

    Returns:
        dict: Pagination information
    """
    try:
        # Calculate pagination
        total_items = query.count()
        total_pages = (total_items + per_page - 1) // per_page

        # Get items for current page
        offset = (page - 1) * per_page
        items = query.offset(offset).limit(per_page).all()

        return {
            'items': items,
            'page': page,
            'per_page': per_page,
            'total_items': total_items,
            'total_pages': total_pages,
            'has_prev': page > 1,
            'has_next': page < total_pages,
            'prev_num': page - 1 if page > 1 else None,
            'next_num': page + 1 if page < total_pages else None
        }
    except Exception:
        return {
            'items': [],
            'page': page,
            'per_page': per_page,
            'total_items': 0,
            'total_pages': 0,
            'has_prev': False,
            'has_next': False,
            'prev_num': None,
            'next_num': None
        }

def get_image_metadata(image_path):
    """Get comprehensive image metadata"""
    try:
        with Image.open(image_path) as img:
            file_size = os.path.getsize(image_path)

            metadata = {
                'filename': os.path.basename(image_path),
                'file_size': file_size,
                'file_size_formatted': format_file_size(file_size),
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode,
                'has_transparency': img.mode in ('RGBA', 'LA') or 'transparency' in img.info,
                'color_count': len(img.getcolors(maxcolors=256*256*256)) if img.mode != 'P' else len(img.getcolors()),
                'file_hash': get_file_hash(image_path),
                'created_date': datetime.fromtimestamp(os.path.getctime(image_path)),
                'modified_date': datetime.fromtimestamp(os.path.getmtime(image_path))
            }

            # Add EXIF data if available
            exif_data = get_image_exif(image_path)
            if exif_data:
                metadata['exif'] = exif_data

            return metadata
    except Exception:
        return None

def create_image_comparison(base_image_path, filtered_image_path, output_path):
    """Create side-by-side comparison image"""
    try:
        with Image.open(base_image_path) as base_img, \
             Image.open(filtered_image_path) as filtered_img:

            # Convert to RGB if necessary
            if base_img.mode != 'RGB':
                base_img = base_img.convert('RGB')
            if filtered_img.mode != 'RGB':
                filtered_img = filtered_img.convert('RGB')

            # Resize images to same dimensions (use smaller dimensions)
            width = min(base_img.width, filtered_img.width)
            height = min(base_img.height, filtered_img.height)

            base_resized = base_img.resize((width, height), Image.Resampling.LANCZOS)
            filtered_resized = filtered_img.resize((width, height), Image.Resampling.LANCZOS)

            # Create comparison image (side by side)
            comparison_width = width * 2 + 10  # 10px gap
            comparison_height = height + 60     # 60px for labels

            comparison_img = Image.new('RGB', (comparison_width, comparison_height), (255, 255, 255))

            # Paste images
            comparison_img.paste(base_resized, (0, 30))
            comparison_img.paste(filtered_resized, (width + 10, 30))

            # Save comparison image
            comparison_img.save(output_path, 'JPEG', quality=85, optimize=True)

            return True
    except Exception:
        return False

def cleanup_temp_files(temp_dir, max_age_hours=24):
    """Clean up temporary files older than specified hours"""
    if not os.path.exists(temp_dir):
        return 0

    cutoff_time = datetime.now().timestamp() - (max_age_hours * 3600)
    deleted_count = 0

    try:
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    if os.path.getmtime(file_path) < cutoff_time:
                        os.remove(file_path)
                        deleted_count += 1
                except Exception:
                    continue
    except Exception:
        pass

    return deleted_count

def is_valid_image_file(file_path):
    """Check if file is a valid image"""
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except Exception:
        return False

def get_relative_path(file_path, base_path='.'):
    """Get relative path from base path"""
    try:
        return os.path.relpath(file_path, base_path).replace('\\', '/')
    except Exception:
        return file_path

def ensure_directory_exists(directory):
    """Ensure directory exists, create if necessary"""
    try:
        os.makedirs(directory, exist_ok=True)
        return True
    except Exception:
        return False