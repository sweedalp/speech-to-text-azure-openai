"""
Unit tests for Speech-to-Text Service
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from speech_service import SpeechToTextService


class TestSpeechToTextService:
    """Test cases for SpeechToTextService class"""
    
    @pytest.fixture
    def service(self):
        """Create SpeechToTextService instance for testing"""
        return SpeechToTextService(
            api_key="test_key",
            endpoint="https://test.openai.azure.com/",
            deployment_name="test-deployment",
            max_retries=3,
            retry_delay=1
        )
    
    def test_initialization(self, service):
        """Test service initialization"""
        assert service is not None
        assert service.deployment_name == "test-deployment"
        assert service.max_retries == 3
        assert service.retry_delay == 1
    
    def test_validate_transcript_valid(self, service):
        """Test transcript validation with valid input"""
        transcript = "This is a valid transcript with sufficient content."
        confidence = 0.95
        
        validation = service.validate_transcript(
            transcript=transcript,
            confidence=confidence,
            confidence_threshold=0.7
        )
        
        assert validation['is_valid'] is True
        assert validation['confidence'] == confidence
        assert validation['word_count'] == 8
        assert validation['confidence_level'] == "High"
        assert len(validation['issues']) == 0
    
    def test_validate_transcript_low_confidence(self, service):
        """Test transcript validation with low confidence"""
        transcript = "Test transcript"
        confidence = 0.5
        
        validation = service.validate_transcript(
            transcript=transcript,
            confidence=confidence,
            confidence_threshold=0.7
        )
        
        assert validation['is_valid'] is False
        assert validation['confidence_level'] == "Low"
        assert len(validation['issues']) > 0
    
    def test_validate_transcript_empty(self, service):
        """Test transcript validation with empty transcript"""
        validation = service.validate_transcript(
            transcript="",
            confidence=0.9,
            confidence_threshold=0.7
        )
        
        assert validation['is_valid'] is False
        assert "empty" in validation['issues'][0].lower()
    
    def test_validate_transcript_very_short(self, service):
        """Test transcript validation with very short transcript"""
        validation = service.validate_transcript(
            transcript="Hi",
            confidence=0.9,
            confidence_threshold=0.7
        )
        
        assert validation['word_count'] == 1
        assert any("short" in issue.lower() for issue in validation['issues'])
    
    def test_validate_transcript_no_confidence(self, service):
        """Test transcript validation without confidence score"""
        validation = service.validate_transcript(
            transcript="Valid transcript without confidence",
            confidence=None,
            confidence_threshold=0.7
        )
        
        assert validation['confidence_level'] == "Unknown"
        assert validation['word_count'] > 0
    
    def test_correct_transcript(self, service):
        """Test transcript correction"""
        original = "The quick brown fox jumps over the lazy dog."
        corrections = {
            "fox": "cat",
            "lazy": "sleepy"
        }
        
        corrected = service.correct_transcript(original, corrections)
        
        assert "cat" in corrected
        assert "sleepy" in corrected
        assert "fox" not in corrected
        assert "lazy" not in corrected
    
    def test_correct_transcript_no_corrections(self, service):
        """Test transcript correction with no corrections"""
        original = "Original transcript."
        corrected = service.correct_transcript(original, None)
        
        assert corrected == original
    
    def test_extract_confidence_with_confidence(self, service):
        """Test confidence extraction when available"""
        mock_segment = Mock()
        mock_segment.confidence = 0.85
        
        confidence = service._extract_confidence(mock_segment)
        assert confidence == 0.85
    
    def test_extract_confidence_with_logprob(self, service):
        """Test confidence extraction from log probability"""
        mock_segment = Mock()
        mock_segment.avg_logprob = -0.2
        delattr(mock_segment, 'confidence')
        
        confidence = service._extract_confidence(mock_segment)
        assert confidence is not None
        assert 0 <= confidence <= 1
    
    def test_extract_confidence_none(self, service):
        """Test confidence extraction when not available"""
        mock_segment = Mock(spec=[])
        
        confidence = service._extract_confidence(mock_segment)
        assert confidence is None
    
    @patch('speech_service.time.sleep')
    def test_transcribe_audio_retry_logic(self, mock_sleep, service, tmp_path):
        """Test retry logic on API errors"""
        # Create a temporary audio file
        audio_file = tmp_path / "test.wav"
        audio_file.write_bytes(b'test content')
        
        # Mock the client to raise an exception
        service.client.audio.transcriptions.create = Mock(
            side_effect=Exception("API Error")
        )
        
        result = service.transcribe_audio(str(audio_file))
        
        assert result['success'] is False
        assert result['attempts'] == 3
        assert 'error' in result
    
    def test_process_response_verbose_json(self, service):
        """Test processing verbose JSON response"""
        mock_response = Mock()
        mock_response.text = "Test transcript"
        mock_response.language = "en"
        mock_response.duration = 10.5
        mock_response.segments = []
        
        result = service._process_response(mock_response, "verbose_json")
        
        assert result['text'] == "Test transcript"
        assert result['language'] == "en"
        assert result['duration'] == 10.5
        assert 'segments' in result
    
    def test_process_response_text(self, service):
        """Test processing text response"""
        mock_response = Mock()
        mock_response.text = "Simple transcript"
        
        result = service._process_response(mock_response, "text")
        
        assert result['text'] == "Simple transcript"
        assert result['avg_confidence'] is None
