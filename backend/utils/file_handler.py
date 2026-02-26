"""
File Handler Utility
Handle file uploads, storage, and management
"""

import os
import shutil
from pathlib import Path
from typing import Optional, Tuple
from core.config import settings


class FileHandler:
    """Handle file operations"""
    
    def __init__(self):
        """Initialize file handler"""
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
    
    def save_uploaded_file(self, file_path: str, content: bytes) -> Tuple[str, int]:
        """
        Save uploaded file
        
        Args:
            file_path: Path where file should be saved
            content: File content as bytes
            
        Returns:
            Tuple of (file_path, file_size)
        """
        full_path = self.upload_dir / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(full_path, 'wb') as f:
            f.write(content)
        
        file_size = os.path.getsize(full_path)
        return str(full_path), file_size
    
    def delete_file(self, file_path: str) -> bool:
        """
        Delete a file
        
        Args:
            file_path: Path to file
            
        Returns:
            True if successful
        """
        try:
            path = Path(file_path)
            if path.exists():
                path.unlink()
                return True
            return False
        except Exception as e:
            print(f"Error deleting file: {str(e)}")
            return False
    
    def get_file_extension(self, filename: str) -> str:
        """Get file extension"""
        return Path(filename).suffix.lower().lstrip('.')
    
    def is_allowed_file(self, filename: str) -> bool:
        """Check if file type is allowed"""
        extension = self.get_file_extension(filename)
        return extension in settings.allowed_extensions_list
    
    def validate_file_size(self, file_size: int) -> bool:
        """Validate file size"""
        return file_size <= settings.MAX_UPLOAD_SIZE
