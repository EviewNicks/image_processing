"""
Validation Utilities
Input validation and error handling functions
"""

import re
import os
from datetime import datetime

class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass

def validate_filter_type(filter_type):
    """Validate filter type parameter"""
    available_filters = [
        'grayscale', 'blur', 'sharpen', 'edge_detection',
        'brightness', 'contrast', 'sepia', 'invert'
    ]

    if not filter_type or not isinstance(filter_type, str):
        raise ValidationError("Filter type is required")

    if filter_type not in available_filters:
        raise ValidationError(f"Invalid filter type. Available filters: {', '.join(available_filters)}")

    return filter_type

def validate_brightness_contrast_factor(factor):
    """Validate brightness or contrast factor"""
    try:
        factor_float = float(factor)
        if not 0.0 <= factor_float <= 2.0:
            raise ValidationError("Factor must be between 0.0 and 2.0")
        return factor_float
    except (ValueError, TypeError):
        raise ValidationError("Factor must be a valid number between 0.0 and 2.0")

def validate_blur_radius(radius):
    """Validate blur radius parameter"""
    try:
        radius_float = float(radius)
        if not 0.1 <= radius_float <= 10.0:
            raise ValidationError("Blur radius must be between 0.1 and 10.0")
        return radius_float
    except (ValueError, TypeError):
        raise ValidationError("Blur radius must be a valid number between 0.1 and 10.0")

def validate_sharpen_factor(factor):
    """Validate sharpen factor parameter"""
    try:
        factor_float = float(factor)
        if not 0.5 <= factor_float <= 3.0:
            raise ValidationError("Sharpen factor must be between 0.5 and 3.0")
        return factor_float
    except (ValueError, TypeError):
        raise ValidationError("Sharpen factor must be a valid number between 0.5 and 3.0")

def validate_filename(filename):
    """Validate filename for security"""
    if not filename or not isinstance(filename, str):
        raise ValidationError("Filename is required")

    # Check for dangerous characters
    dangerous_chars = ['..', '/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in dangerous_chars:
        if char in filename:
            raise ValidationError(f"Filename contains invalid character: {char}")

    # Check file extension
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
    ext = os.path.splitext(filename.lower())[1]
    if ext not in allowed_extensions:
        raise ValidationError(f"File extension not allowed. Allowed: {', '.join(allowed_extensions)}")

    return filename

def validate_image_id(image_id):
    """Validate image ID parameter"""
    try:
        image_id_int = int(image_id)
        if image_id_int <= 0:
            raise ValidationError("Image ID must be a positive integer")
        return image_id_int
    except (ValueError, TypeError):
        raise ValidationError("Invalid image ID format")

def validate_page_number(page):
    """Validate pagination page number"""
    try:
        page_int = int(page)
        if page_int < 1:
            raise ValidationError("Page number must be at least 1")
        return page_int
    except (ValueError, TypeError):
        raise ValidationError("Invalid page number format")

def validate_date_range(start_date=None, end_date=None):
    """Validate date range parameters"""
    format_error = "Date must be in YYYY-MM-DD format"

    def parse_date(date_str):
        if not date_str:
            return None
        try:
            return datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            raise ValidationError(format_error)

    start = parse_date(start_date)
    end = parse_date(end_date)

    if start and end and start > end:
        raise ValidationError("Start date cannot be after end date")

    return start, end

def validate_search_query(query):
    """Validate search query parameter"""
    if query is None:
        return ""

    if not isinstance(query, str):
        raise ValidationError("Search query must be a string")

    # Remove potentially dangerous characters
    cleaned_query = re.sub(r'[<>"\']', '', query.strip())

    if len(cleaned_query) > 100:
        raise ValidationError("Search query too long (max 100 characters)")

    return cleaned_query

def validate_file_size(file_size, max_size_mb=16):
    """Validate file size"""
    max_size_bytes = max_size_mb * 1024 * 1024

    if file_size > max_size_bytes:
        raise ValidationError(f"File size too large. Maximum allowed: {max_size_mb}MB")

    return file_size

def validate_image_dimensions(width, height, max_dimension=2048):
    """Validate image dimensions"""
    if width > max_dimension or height > max_dimension:
        raise ValidationError(f"Image dimensions too large. Maximum allowed: {max_dimension}x{max_dimension}")

    return width, height

def sanitize_string(input_string, max_length=255):
    """Sanitize string input"""
    if not isinstance(input_string, str):
        return ""

    # Remove HTML tags
    cleaned = re.sub(r'<[^>]+>', '', input_string)

    # Remove extra whitespace
    cleaned = ' '.join(cleaned.split())

    # Truncate if too long
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length].rsplit(' ', 1)[0]

    return cleaned.strip()

def validate_sort_field(field, allowed_fields):
    """Validate sort field parameter"""
    if field not in allowed_fields:
        raise ValidationError(f"Invalid sort field. Allowed: {', '.join(allowed_fields)}")

    return field

def validate_sort_order(order):
    """Validate sort order parameter"""
    if order not in ['asc', 'desc']:
        raise ValidationError("Sort order must be 'asc' or 'desc'")

    return order

def validate_json_data(data, required_fields=None):
    """Validate JSON data structure"""
    if not isinstance(data, dict):
        raise ValidationError("Invalid data format")

    if required_fields:
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            raise ValidationError(f"Missing required fields: {', '.join(missing_fields)}")

    return True