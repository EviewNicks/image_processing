"""
File Management Service
Handles file upload, storage, and organization
"""

import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename
from PIL import Image

class FileManager:
    """Service class for managing file operations"""

    def __init__(self, upload_folder=None, processed_folder=None):
        # Import here to avoid circular imports
        from app import create_app
        app = create_app()

        # Use configured paths or defaults
        self.upload_folder = upload_folder or app.config['UPLOAD_FOLDER']
        self.processed_folder = processed_folder or app.config['PROCESSED_FOLDER']
        self.allowed_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}
        self.max_file_size = 16 * 1024 * 1024  # 16MB
        self.max_image_dimension = 4096

    def is_allowed_file(self, filename):
        """Check if file extension is allowed"""
        return os.path.splitext(filename.lower())[1] in self.allowed_extensions

    def generate_unique_filename(self, original_filename):
        """Generate secure unique filename"""
        # Get file extension
        ext = os.path.splitext(original_filename)[1].lower()

        # Generate UUID-based filename
        unique_id = str(uuid.uuid4())
        secure_name = secure_filename(original_filename)
        name_without_ext = os.path.splitext(secure_name)[0]

        # Combine: original_name_uuid.ext
        return f"{name_without_ext}_{unique_id[:8]}{ext}"

    def get_today_folder(self):
        """Get today's folder path for organized storage"""
        today = datetime.now().strftime('%Y-%m-%d')
        return today

    def create_today_folders(self):
        """Create today's folders for uploads and processed images"""
        today_folder = self.get_today_folder()

        upload_path = os.path.join(self.upload_folder, today_folder)
        processed_path = os.path.join(self.processed_folder, today_folder)

        os.makedirs(upload_path, exist_ok=True)
        os.makedirs(processed_path, exist_ok=True)

        return upload_path, processed_path

    def validate_uploaded_file(self, file):
        """Validate uploaded file before processing"""
        if file is None or file.filename == '':
            raise ValueError("No file selected")

        if not self.is_allowed_file(file.filename):
            raise ValueError("File type not allowed. Please upload JPG, PNG, BMP, or GIF files.")

        # Check file size (if available)
        if hasattr(file, 'content_length') and file.content_length:
            if file.content_length > self.max_file_size:
                raise ValueError(f"File too large. Maximum size is {self.max_file_size // (1024*1024)}MB")

        return True

    def save_uploaded_file(self, file):
        """
        Save uploaded file with validation and organization

        Args:
            file: Werkzeug FileStorage object

        Returns:
            dict: Contains file information
        """
        self.validate_uploaded_file(file)

        # Generate unique filename
        original_filename = file.filename
        unique_filename = self.generate_unique_filename(original_filename)

        # Create today's folders
        upload_path, _ = self.create_today_folders()

        # Full file path
        file_path = os.path.join(upload_path, unique_filename)

        try:
            # Save file
            file.save(file_path)

            # Validate image integrity
            self.validate_image_file(file_path)

            # Generate relative path for frontend access
            relative_path = os.path.join('static/uploads', self.get_today_folder(), unique_filename)

            return {
                'success': True,
                'original_filename': original_filename,
                'unique_filename': unique_filename,
                'file_path': file_path,
                'relative_path': relative_path.replace('\\', '/'),  # Normalize path separators
                'file_size': os.path.getsize(file_path),
                'upload_date': datetime.now()
            }

        except Exception as e:
            # Clean up file if save failed
            if os.path.exists(file_path):
                os.remove(file_path)
            raise ValueError(f"Failed to save file: {str(e)}")

    def validate_image_file(self, file_path):
        """Validate that file is a valid image"""
        try:
            with Image.open(file_path) as img:
                img.verify()  # Verify image integrity

            # Reopen to check dimensions
            with Image.open(file_path) as img:
                width, height = img.size

                if width > self.max_image_dimension or height > self.max_image_dimension:
                    raise ValueError(f"Image dimensions too large. Maximum is {self.max_image_dimension}x{self.max_image_dimension}")

        except Exception as e:
            if "cannot identify image file" in str(e):
                raise ValueError("Invalid or corrupted image file")
            else:
                raise ValueError(f"Image validation failed: {str(e)}")

    def get_image_info(self, file_path):
        """Get image information"""
        try:
            with Image.open(file_path) as img:
                return {
                    'width': img.width,
                    'height': img.height,
                    'format': img.format,
                    'mode': img.mode,
                    'size_bytes': os.path.getsize(file_path)
                }
        except Exception:
            return None

    def save_processed_image(self, processed_image, original_filename, filter_type):
        """
        Save processed image with organized naming

        Args:
            processed_image: PIL Image object
            original_filename: Original image filename
            filter_type: Applied filter type

        Returns:
            dict: Contains processed file information
        """
        # Generate processed filename
        base_name = os.path.splitext(original_filename)[0]
        ext = os.path.splitext(original_filename)[1] or '.jpg'

        processed_filename = f"{base_name}_{filter_type}{ext}"

        # Create today's folders
        _, processed_path = self.create_today_folders()

        # Full file path
        file_path = os.path.join(processed_path, processed_filename)

        try:
            # Save processed image
            processed_image.save(file_path, quality=85, optimize=True)

            # Generate relative path for frontend access
            relative_path = os.path.join('static/processed', self.get_today_folder(), processed_filename)

            return {
                'success': True,
                'processed_filename': processed_filename,
                'file_path': file_path,
                'relative_path': relative_path.replace('\\', '/'),  # Normalize path separators
                'file_size': os.path.getsize(file_path),
                'filter_type': filter_type
            }

        except Exception as e:
            raise ValueError(f"Failed to save processed image: {str(e)}")

    def delete_file(self, file_path):
        """Safely delete a file"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
        except Exception:
            pass
        return False

    def cleanup_old_files(self, days_old=30):
        """Clean up files older than specified days"""
        cutoff_date = datetime.now().timestamp() - (days_old * 24 * 60 * 60)

        deleted_count = 0

        for folder in [self.upload_folder, self.processed_folder]:
            if not os.path.exists(folder):
                continue

            for root, dirs, files in os.walk(folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        if os.path.getmtime(file_path) < cutoff_date:
                            if self.delete_file(file_path):
                                deleted_count += 1
                    except Exception:
                        continue

        return deleted_count

    def get_storage_info(self):
        """Get storage usage information"""
        total_size = 0
        file_count = 0

        for folder in [self.upload_folder, self.processed_folder]:
            if not os.path.exists(folder):
                continue

            for root, dirs, files in os.walk(folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        total_size += os.path.getsize(file_path)
                        file_count += 1
                    except Exception:
                        continue

        return {
            'total_files': file_count,
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'upload_folder': self.upload_folder,
            'processed_folder': self.processed_folder
        }