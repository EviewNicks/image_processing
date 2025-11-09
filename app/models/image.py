"""
Image model for storing processed image information
"""
from datetime import datetime
from app.extensions import db

class Image(db.Model):
    """Image processing record model"""

    __tablename__ = 'images'

    id = db.Column(db.Integer, primary_key=True)
    original_name = db.Column(db.String(255), nullable=False)
    processed_name = db.Column(db.String(255), nullable=False)
    filter_type = db.Column(db.String(50), nullable=False)
    process_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    file_size = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f'<Image {self.original_name} -> {self.filter_type}>'

    def to_dict(self):
        """Convert image object to dictionary"""
        return {
            'id': self.id,
            'original_name': self.original_name,
            'processed_name': self.processed_name,
            'filter_type': self.filter_type,
            'process_date': self.process_date.isoformat() if self.process_date else None,
            'file_size': self.file_size
        }

    @classmethod
    def get_all_images(cls):
        """Get all processed images"""
        return cls.query.order_by(cls.process_date.desc()).all()

    @classmethod
    def get_by_id(cls, image_id):
        """Get image by ID"""
        return cls.query.get_or_404(image_id)