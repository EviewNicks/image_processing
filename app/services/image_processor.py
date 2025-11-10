"""
Image Processing Service
Handles all image filtering operations using PIL/Pillow
"""

import os
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import numpy as np

class ImageProcessor:
    """Service class for processing images with various filters"""

    SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}

    @staticmethod
    def is_valid_image_format(filename):
        """Check if file format is supported"""
        return os.path.splitext(filename.lower())[1] in ImageProcessor.SUPPORTED_FORMATS

    @staticmethod
    def apply_grayscale(image):
        """Convert image to grayscale"""
        try:
            return image.convert('L').convert('RGB')
        except Exception as e:
            raise ValueError(f"Grayscale filter failed: {str(e)}")

    @staticmethod
    def apply_blur(image, radius=2):
        """Apply blur filter with adjustable radius"""
        try:
            return image.filter(ImageFilter.GaussianBlur(radius=radius))
        except Exception as e:
            raise ValueError(f"Blur filter failed: {str(e)}")

    @staticmethod
    def apply_sharpen(image, factor=1.5):
        """Apply sharpen filter with custom intensity"""
        try:
            enhancer = ImageEnhance.Sharpness(image)
            return enhancer.enhance(factor)
        except Exception as e:
            raise ValueError(f"Sharpen filter failed: {str(e)}")

    @staticmethod
    def apply_edge_detection(image):
        """Apply edge detection filter"""
        try:
            # Convert to grayscale first for better edge detection
            gray = image.convert('L')
            # Apply edge detection
            edges = gray.filter(ImageFilter.FIND_EDGES)
            # Convert back to RGB for consistency
            return edges.convert('RGB')
        except Exception as e:
            raise ValueError(f"Edge detection filter failed: {str(e)}")

    @staticmethod
    def apply_brightness(image, factor=1.2):
        """Adjust brightness (0.0 = black, 2.0 = very bright)"""
        try:
            if not 0.0 <= factor <= 2.0:
                raise ValueError("Brightness factor must be between 0.0 and 2.0")
            enhancer = ImageEnhance.Brightness(image)
            return enhancer.enhance(factor)
        except Exception as e:
            raise ValueError(f"Brightness adjustment failed: {str(e)}")

    @staticmethod
    def apply_contrast(image, factor=1.5):
        """Adjust contrast (0.0 = gray, 2.0 = high contrast)"""
        try:
            if not 0.0 <= factor <= 2.0:
                raise ValueError("Contrast factor must be between 0.0 and 2.0")
            enhancer = ImageEnhance.Contrast(image)
            return enhancer.enhance(factor)
        except Exception as e:
            raise ValueError(f"Contrast adjustment failed: {str(e)}")

    @staticmethod
    def apply_sepia(image):
        """Apply sepia tone effect"""
        try:
            # Convert to RGB if not already
            if image.mode != 'RGB':
                image = image.convert('RGB')

            # Sepia transformation matrix
            pixels = np.array(image)

            # Sepia transformation
            tr = 0.393 * pixels[:, :, 0] + 0.769 * pixels[:, :, 1] + 0.189 * pixels[:, :, 2]
            tg = 0.349 * pixels[:, :, 0] + 0.686 * pixels[:, :, 1] + 0.168 * pixels[:, :, 2]
            tb = 0.272 * pixels[:, :, 0] + 0.534 * pixels[:, :, 1] + 0.131 * pixels[:, :, 2]

            # Create new image with sepia values
            sepia_pixels = np.stack([tr, tg, tb], axis=2)

            # Clip values to valid range
            sepia_pixels = np.clip(sepia_pixels, 0, 255).astype(np.uint8)

            return Image.fromarray(sepia_pixels)
        except Exception as e:
            raise ValueError(f"Sepia filter failed: {str(e)}")

    @staticmethod
    def apply_invert(image):
        """Invert image colors"""
        try:
            return ImageOps.invert(image)
        except Exception as e:
            raise ValueError(f"Invert filter failed: {str(e)}")

    @classmethod
    def apply_filter(cls, image, filter_type, **kwargs):
        """
        Apply specified filter to image

        Args:
            image: PIL Image object
            filter_type: String name of filter to apply
            **kwargs: Additional parameters for filters

        Returns:
            Processed PIL Image object
        """
        if not isinstance(image, Image.Image):
            raise ValueError("Input must be a PIL Image object")

        filter_map = {
            'grayscale': cls.apply_grayscale,
            'blur': cls.apply_blur,
            'sharpen': cls.apply_sharpen,
            'edge_detection': cls.apply_edge_detection,
            'brightness': cls.apply_brightness,
            'contrast': cls.apply_contrast,
            'sepia': cls.apply_sepia,
            'invert': cls.apply_invert
        }

        if filter_type not in filter_map:
            raise ValueError(f"Unknown filter type: {filter_type}")

        return filter_map[filter_type](image, **kwargs)

    @classmethod
    def get_available_filters(cls):
        """Get list of available filters with descriptions"""
        return {
            'grayscale': 'Convert image to black and white',
            'blur': 'Apply blur effect with adjustable intensity',
            'sharpen': 'Enhance image sharpness',
            'edge_detection': 'Detect and highlight edges',
            'brightness': 'Adjust image brightness',
            'contrast': 'Adjust image contrast',
            'sepia': 'Apply vintage sepia tone',
            'invert': 'Invert all colors in the image'
        }

    @staticmethod
    def resize_image(image, max_size=1024):
        """Resize image if it's too large to prevent memory issues"""
        if image.mode != 'RGB':
            image = image.convert('RGB')

        width, height = image.size

        # Calculate new size if image is too large
        if width > max_size or height > max_size:
            ratio = min(max_size / width, max_size / height)
            new_width = int(width * ratio)
            new_height = int(height * ratio)

            return image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        return image

    @staticmethod
    def save_image(image, output_path, quality=85):
        """
        Save processed image to specified path

        Args:
            image: PIL Image object to save
            output_path: Path where to save the image
            quality: JPEG quality (1-100), ignored for PNG
        """
        try:
            # Ensure output directory exists
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            # Save with appropriate format
            if output_path.lower().endswith('.png'):
                image.save(output_path, 'PNG', optimize=True)
            else:
                image.save(output_path, 'JPEG', quality=quality, optimize=True)

        except Exception as e:
            raise ValueError(f"Failed to save image: {str(e)}")