"""
Unit tests for Audio Handler
"""
import pytest
import os
from pathlib import Path
from audio_handler import AudioHandler


class TestAudioHandler:
    """Test cases for AudioHandler class"""
    
    @pytest.fixture
    def audio_handler(self):
        """Create AudioHandler instance for testing"""
        supported_formats = ['.wav', '.mp3', '.m4a', '.flac', '.ogg']
        return AudioHandler(supported_formats)
    
    @pytest.fixture
    def sample_audio_file(self, tmp_path):
        """Create a temporary sample audio file"""
        audio_file = tmp_path / "test_audio.wav"
        # Create a dummy file with some content
        audio_file.write_bytes(b'RIFF' + b'\x00' * 100)
        return str(audio_file)
    
    def test_initialization(self, audio_handler):
        """Test AudioHandler initialization"""
        assert audio_handler is not None
        assert '.wav' in audio_handler.supported_formats
        assert '.mp3' in audio_handler.supported_formats
    
    def test_validate_audio_file_success(self, audio_handler, sample_audio_file):
        """Test successful audio file validation"""
        result = audio_handler.validate_audio_file(sample_audio_file)
        assert result is True
    
    def test_validate_audio_file_not_found(self, audio_handler):
        """Test validation with non-existent file"""
        with pytest.raises(FileNotFoundError):
            audio_handler.validate_audio_file("nonexistent_file.wav")
    
    def test_validate_audio_file_unsupported_format(self, audio_handler, tmp_path):
        """Test validation with unsupported format"""
        unsupported_file = tmp_path / "test.txt"
        unsupported_file.write_text("dummy content")
        
        with pytest.raises(ValueError, match="Unsupported audio format"):
            audio_handler.validate_audio_file(str(unsupported_file))
    
    def test_validate_audio_file_empty(self, audio_handler, tmp_path):
        """Test validation with empty file"""
        empty_file = tmp_path / "empty.wav"
        empty_file.write_bytes(b'')
        
        with pytest.raises(ValueError, match="empty"):
            audio_handler.validate_audio_file(str(empty_file))
    
    def test_get_file_info(self, audio_handler, sample_audio_file):
        """Test getting file information"""
        info = audio_handler.get_file_info(sample_audio_file)
        
        assert 'path' in info
        assert 'name' in info
        assert 'extension' in info
        assert 'size_bytes' in info
        assert 'size_mb' in info
        assert info['extension'] == '.wav'
        assert info['size_bytes'] > 0
    
    def test_check_file_size(self, audio_handler, sample_audio_file):
        """Test file size checking"""
        is_within_limit, size_mb = audio_handler.check_file_size(
            sample_audio_file,
            max_size_mb=1.0
        )
        
        assert isinstance(is_within_limit, bool)
        assert isinstance(size_mb, float)
        assert size_mb > 0
    
    def test_check_file_size_exceeds_limit(self, audio_handler, tmp_path):
        """Test file size exceeding limit"""
        large_file = tmp_path / "large.wav"
        # Create a file larger than 1 MB
        large_file.write_bytes(b'\x00' * (2 * 1024 * 1024))
        
        is_within_limit, size_mb = audio_handler.check_file_size(
            str(large_file),
            max_size_mb=1.0
        )
        
        assert is_within_limit is False
        assert size_mb > 1.0
