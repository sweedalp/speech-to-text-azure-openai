"""
Integration tests for Speech-to-Text utility
"""
import pytest
import os
from pathlib import Path
from unittest.mock import Mock, patch

from config import Config
from audio_handler import AudioHandler
from speech_service import SpeechToTextService


class TestIntegration:
    """Integration tests for the complete workflow"""
    
    @pytest.fixture
    def setup_config(self, monkeypatch):
        """Setup test configuration"""
        monkeypatch.setenv('AZURE_OPENAI_API_KEY', 'test_key')
        monkeypatch.setenv('AZURE_OPENAI_ENDPOINT', 'https://test.openai.azure.com/')
        monkeypatch.setenv('AZURE_DEPLOYMENT_NAME', 'test-deployment')
        Config.AZURE_OPENAI_API_KEY = 'test_key'
        Config.AZURE_OPENAI_ENDPOINT = 'https://test.openai.azure.com/'
        Config.AZURE_DEPLOYMENT_NAME = 'test-deployment'
    
    def test_config_validation_success(self, setup_config):
        """Test successful configuration validation"""
        result = Config.validate()
        assert result is True
    
    def test_config_validation_missing_key(self, monkeypatch):
        """Test configuration validation with missing API key"""
        monkeypatch.setenv('AZURE_OPENAI_API_KEY', '')
        Config.AZURE_OPENAI_API_KEY = ''
        
        with pytest.raises(ValueError, match="Configuration errors"):
            Config.validate()
    
    def test_audio_handler_and_service_integration(self, setup_config, tmp_path):
        """Test integration between audio handler and service"""
        # Create audio handler
        audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)
        
        # Create a test audio file
        audio_file = tmp_path / "test.wav"
        audio_file.write_bytes(b'RIFF' + b'\x00' * 1000)
        
        # Validate audio file
        assert audio_handler.validate_audio_file(str(audio_file)) is True
        
        # Get file info
        file_info = audio_handler.get_file_info(str(audio_file))
        assert file_info['extension'] == '.wav'
        
        # Check file size
        is_within_limit, size_mb = audio_handler.check_file_size(
            str(audio_file),
            Config.MAX_FILE_SIZE_MB
        )
        assert is_within_limit is True
    
    def test_full_workflow_mock(self, setup_config, tmp_path):
        """Test full workflow with mocked API"""
        # Create audio file
        audio_file = tmp_path / "test.mp3"
        audio_file.write_bytes(b'\xFF\xFB' + b'\x00' * 1000)  # MP3 header
        
        # Initialize components
        audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME
        )
        
        # Validate audio
        assert audio_handler.validate_audio_file(str(audio_file)) is True
        
        # Mock API response
        mock_response = Mock()
        mock_response.text = "This is a test transcription."
        mock_response.language = "en"
        mock_response.duration = 5.0
        mock_response.segments = []
        
        with patch.object(
            service.client.audio.transcriptions,
            'create',
            return_value=mock_response
        ):
            result = service.transcribe_audio(str(audio_file))
            
            assert result['success'] is True
            assert result['text'] == "This is a test transcription."
            assert result['language'] == "en"
        
        # Validate transcript
        validation = service.validate_transcript(
            transcript=result['text'],
            confidence=0.9,
            confidence_threshold=Config.CONFIDENCE_THRESHOLD
        )
        
        assert validation['is_valid'] is True
        assert validation['word_count'] == 5
    
    def test_supported_formats(self, setup_config):
        """Test all supported audio formats"""
        audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)
        
        for fmt in Config.SUPPORTED_FORMATS:
            assert fmt in audio_handler.supported_formats
    
    def test_confidence_interpretation(self, setup_config):
        """Test confidence score interpretation"""
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME
        )
        
        # High confidence
        validation_high = service.validate_transcript(
            "Test", 0.95, Config.CONFIDENCE_THRESHOLD
        )
        assert validation_high['confidence_level'] == "High"
        
        # Medium confidence
        validation_medium = service.validate_transcript(
            "Test", 0.75, Config.CONFIDENCE_THRESHOLD
        )
        assert validation_medium['confidence_level'] == "Medium"
        
        # Low confidence
        validation_low = service.validate_transcript(
            "Test", 0.5, Config.CONFIDENCE_THRESHOLD
        )
        assert validation_low['confidence_level'] == "Low"
