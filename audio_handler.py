"""
Audio file handling utility for multi-modal inputs
Supports various audio formats and preprocessing
"""
import os
from pathlib import Path
from typing import Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class AudioHandler:
    """Handle audio file format validation and processing"""
    
    def __init__(self, supported_formats: list):
        """
        Initialize AudioHandler
        
        Args:
            supported_formats: List of supported audio file extensions
        """
        self.supported_formats = [fmt.lower() for fmt in supported_formats]
    
    def validate_audio_file(self, file_path: str) -> bool:
        """
        Validate if audio file exists and has supported format
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            bool: True if valid, raises exception otherwise
        """
        path = Path(file_path)
        
        # Check if file exists
        if not path.exists():
            raise FileNotFoundError(f"Audio file not found: {file_path}")
        
        # Check if it's a file (not a directory)
        if not path.is_file():
            raise ValueError(f"Path is not a file: {file_path}")
        
        # Check file extension
        file_ext = path.suffix.lower()
        if file_ext not in self.supported_formats:
            raise ValueError(
                f"Unsupported audio format: {file_ext}. "
                f"Supported formats: {', '.join(self.supported_formats)}"
            )
        
        # Check file size (basic check)
        file_size_mb = path.stat().st_size / (1024 * 1024)
        if file_size_mb == 0:
            raise ValueError(f"Audio file is empty: {file_path}")
        
        logger.info(f"Valid audio file: {file_path} ({file_size_mb:.2f} MB)")
        return True
    
    def get_file_info(self, file_path: str) -> dict:
        """
        Get information about the audio file
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            dict: File information including size, format, etc.
        """
        path = Path(file_path)
        file_stat = path.stat()
        
        return {
            'path': str(path.absolute()),
            'name': path.name,
            'extension': path.suffix.lower(),
            'size_bytes': file_stat.st_size,
            'size_mb': file_stat.st_size / (1024 * 1024),
        }
    
    def check_file_size(self, file_path: str, max_size_mb: float) -> Tuple[bool, float]:
        """
        Check if file size is within limits
        
        Args:
            file_path: Path to the audio file
            max_size_mb: Maximum allowed size in MB
            
        Returns:
            Tuple[bool, float]: (is_within_limit, actual_size_mb)
        """
        path = Path(file_path)
        size_mb = path.stat().st_size / (1024 * 1024)
        is_within_limit = size_mb <= max_size_mb
        
        if not is_within_limit:
            logger.warning(
                f"File size ({size_mb:.2f} MB) exceeds limit ({max_size_mb} MB)"
            )
        
        return is_within_limit, size_mb
    
    @staticmethod
    def prepare_audio_for_api(file_path: str) -> tuple:
        """
        Prepare audio file for API submission
        
        Args:
            file_path: Path to the audio file
            
        Returns:
            tuple: (file_object, filename)
        """
        path = Path(file_path)
        return (open(file_path, 'rb'), path.name)
