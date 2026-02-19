"""
Speech-to-Text service using Azure OpenAI Whisper API
Includes retry logic, confidence scoring, and transcript validation
"""
import time
import logging
from typing import Optional, Dict, Any
from openai import AzureOpenAI
from openai import OpenAIError, APIError, RateLimitError, APIConnectionError

logger = logging.getLogger(__name__)


class SpeechToTextService:
    """Service for converting speech to text using Azure OpenAI"""
    
    def __init__(
        self,
        api_key: str,
        endpoint: str,
        deployment_name: str,
        api_version: str = "2024-02-01",
        max_retries: int = 3,
        retry_delay: int = 2
    ):
        """
        Initialize Speech-to-Text service
        
        Args:
            api_key: Azure OpenAI API key
            endpoint: Azure OpenAI endpoint URL
            deployment_name: Azure OpenAI deployment name
            api_version: API version to use
            max_retries: Maximum number of retry attempts
            retry_delay: Delay between retries in seconds
        """
        self.client = AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=endpoint
        )
        self.deployment_name = deployment_name
        self.max_retries = max_retries
        self.retry_delay = retry_delay
    
    def transcribe_audio(
        self,
        audio_file_path: str,
        language: Optional[str] = None,
        prompt: Optional[str] = None,
        response_format: str = "verbose_json"
    ) -> Dict[str, Any]:
        """
        Transcribe audio file to text with retry logic
        
        Args:
            audio_file_path: Path to the audio file
            language: Optional language code (e.g., 'en', 'es')
            prompt: Optional prompt to guide transcription
            response_format: Format of response (json, text, srt, verbose_json, vtt)
            
        Returns:
            Dict containing transcript and metadata
        """
        attempt = 0
        last_exception = None
        
        while attempt < self.max_retries:
            try:
                logger.info(f"Transcription attempt {attempt + 1}/{self.max_retries}")
                
                with open(audio_file_path, 'rb') as audio_file:
                    # Call Azure OpenAI Whisper API
                    response = self.client.audio.transcriptions.create(
                        model=self.deployment_name,
                        file=audio_file,
                        language=language,
                        prompt=prompt,
                        response_format=response_format
                    )
                
                # Process response based on format
                result = self._process_response(response, response_format)
                result['attempts'] = attempt + 1
                result['success'] = True
                
                logger.info("Transcription successful")
                return result
            
            except RateLimitError as e:
                last_exception = e
                logger.warning(f"Rate limit error on attempt {attempt + 1}: {e}")
                wait_time = self.retry_delay * (2 ** attempt)  # Exponential backoff
                logger.info(f"Waiting {wait_time} seconds before retry...")
                time.sleep(wait_time)
            
            except APIConnectionError as e:
                last_exception = e
                logger.warning(f"API connection error on attempt {attempt + 1}: {e}")
                time.sleep(self.retry_delay)
            
            except APIError as e:
                last_exception = e
                logger.error(f"API error on attempt {attempt + 1}: {e}")
                # Don't retry on certain errors (e.g., invalid audio format)
                if e.status_code in [400, 415]:
                    break
                time.sleep(self.retry_delay)
            
            except OpenAIError as e:
                last_exception = e
                logger.error(f"OpenAI error on attempt {attempt + 1}: {e}")
                time.sleep(self.retry_delay)
            
            except Exception as e:
                last_exception = e
                logger.error(f"Unexpected error on attempt {attempt + 1}: {e}")
                time.sleep(self.retry_delay)
            
            attempt += 1
        
        # All retries failed
        logger.error(f"Transcription failed after {self.max_retries} attempts")
        return {
            'success': False,
            'error': str(last_exception),
            'attempts': attempt,
            'text': None
        }
    
    def _process_response(self, response: Any, response_format: str) -> Dict[str, Any]:
        """
        Process API response based on format
        
        Args:
            response: API response object
            response_format: Format of the response
            
        Returns:
            Dict with processed transcript and metadata
        """
        result = {}
        
        if response_format == "verbose_json":
            # Extract detailed information
            result['text'] = response.text
            result['language'] = getattr(response, 'language', None)
            result['duration'] = getattr(response, 'duration', None)
            
            # Extract segments with timestamps if available
            if hasattr(response, 'segments') and response.segments:
                result['segments'] = [
                    {
                        'id': seg.id,
                        'start': seg.start,
                        'end': seg.end,
                        'text': seg.text,
                        'confidence': self._extract_confidence(seg)
                    }
                    for seg in response.segments
                ]
                
                # Calculate average confidence
                confidences = [
                    self._extract_confidence(seg)
                    for seg in response.segments
                ]
                valid_confidences = [c for c in confidences if c is not None]
                if valid_confidences:
                    result['avg_confidence'] = sum(valid_confidences) / len(valid_confidences)
                else:
                    result['avg_confidence'] = None
            else:
                result['segments'] = []
                result['avg_confidence'] = None
        
        elif response_format in ["json", "text"]:
            result['text'] = response.text if hasattr(response, 'text') else str(response)
            result['language'] = getattr(response, 'language', None)
            result['avg_confidence'] = None
            result['segments'] = []
        
        else:  # srt, vtt
            result['text'] = str(response)
            result['avg_confidence'] = None
            result['segments'] = []
        
        return result
    
    @staticmethod
    def _extract_confidence(segment: Any) -> Optional[float]:
        """Extract confidence score from segment if available"""
        # Note: Azure OpenAI Whisper API may not always provide confidence scores
        # This is a placeholder for when they become available
        if hasattr(segment, 'confidence'):
            return segment.confidence
        elif hasattr(segment, 'avg_logprob'):
            # Convert log probability to confidence-like score
            return min(1.0, max(0.0, (segment.avg_logprob + 1.0) / 1.0))
        return None
    
    def validate_transcript(
        self,
        transcript: str,
        confidence: Optional[float],
        confidence_threshold: float = 0.7
    ) -> Dict[str, Any]:
        """
        Validate transcript quality based on confidence score
        
        Args:
            transcript: The transcribed text
            confidence: Confidence score (0-1)
            confidence_threshold: Minimum acceptable confidence
            
        Returns:
            Dict with validation results
        """
        validation = {
            'is_valid': True,
            'issues': [],
            'confidence': confidence,
            'word_count': len(transcript.split()) if transcript else 0,
            'char_count': len(transcript) if transcript else 0
        }
        
        # Check if transcript is empty
        if not transcript or not transcript.strip():
            validation['is_valid'] = False
            validation['issues'].append("Transcript is empty")
        
        # Check confidence score
        if confidence is not None:
            if confidence < confidence_threshold:
                validation['is_valid'] = False
                validation['issues'].append(
                    f"Low confidence score: {confidence:.2f} < {confidence_threshold}"
                )
            
            # Add confidence interpretation
            if confidence >= 0.9:
                validation['confidence_level'] = "High"
            elif confidence >= confidence_threshold:
                validation['confidence_level'] = "Medium"
            else:
                validation['confidence_level'] = "Low"
        else:
            validation['confidence_level'] = "Unknown"
        
        # Check for very short transcripts (might indicate issues)
        if validation['word_count'] < 3 and validation['word_count'] > 0:
            validation['issues'].append("Transcript is very short")
        
        return validation
    
    def correct_transcript(
        self,
        transcript: str,
        corrections: Optional[Dict[str, str]] = None
    ) -> str:
        """
        Apply corrections to transcript
        
        Args:
            transcript: Original transcript
            corrections: Dictionary of {wrong: correct} replacements
            
        Returns:
            Corrected transcript
        """
        if not corrections:
            return transcript
        
        corrected = transcript
        for wrong, correct in corrections.items():
            corrected = corrected.replace(wrong, correct)
        
        logger.info(f"Applied {len(corrections)} corrections")
        return corrected
