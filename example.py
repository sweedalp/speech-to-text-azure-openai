"""
Example script demonstrating programmatic use of Speech-to-Text service
"""
from pathlib import Path
from config import Config
from audio_handler import AudioHandler
from speech_service import SpeechToTextService
from logger_util import setup_logger

# Setup logger
logger = setup_logger(name='Example', log_level='INFO', console_output=True)

def transcribe_audio_example(audio_file_path: str):
    """
    Example function showing how to use the Speech-to-Text service programmatically
    
    Args:
        audio_file_path: Path to the audio file to transcribe
    """
    try:
        # Validate configuration
        logger.info("Validating configuration...")
        Config.validate()
        Config.create_directories()
        
        # Initialize audio handler
        audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)
        
        # Validate audio file
        logger.info(f"Validating audio file: {audio_file_path}")
        audio_handler.validate_audio_file(audio_file_path)
        
        # Get file information
        file_info = audio_handler.get_file_info(audio_file_path)
        logger.info(f"File: {file_info['name']} ({file_info['size_mb']:.2f} MB)")
        
        # Initialize speech service
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME,
            max_retries=Config.MAX_RETRIES,
            retry_delay=Config.RETRY_DELAY
        )
        
        # Transcribe audio
        logger.info("Starting transcription...")
        result = service.transcribe_audio(
            audio_file_path=audio_file_path,
            language='en',  # Optional: specify language code
            prompt=None,    # Optional: provide context
            response_format='verbose_json'
        )
        
        if not result.get('success'):
            logger.error(f"Transcription failed: {result.get('error')}")
            return None
        
        logger.info("Transcription successful!")
        
        # Display results
        print("\n" + "="*60)
        print("TRANSCRIPTION RESULT")
        print("="*60)
        print(f"Text: {result.get('text', 'N/A')}")
        print(f"Language: {result.get('language', 'N/A')}")
        print(f"Duration: {result.get('duration', 'N/A')} seconds")
        print(f"Attempts: {result.get('attempts', 'N/A')}")
        
        if result.get('avg_confidence') is not None:
            print(f"Avg Confidence: {result['avg_confidence']:.2%}")
        
        # Validate transcript
        validation = service.validate_transcript(
            transcript=result.get('text', ''),
            confidence=result.get('avg_confidence'),
            confidence_threshold=Config.CONFIDENCE_THRESHOLD
        )
        
        print(f"\nValidation:")
        print(f"  Valid: {validation['is_valid']}")
        print(f"  Word Count: {validation['word_count']}")
        print(f"  Confidence Level: {validation['confidence_level']}")
        
        if validation['issues']:
            print(f"  Issues: {', '.join(validation['issues'])}")
        
        # Optional: Apply corrections
        corrections = {
            # Add your corrections here
            # "wrong_word": "correct_word"
        }
        
        if corrections:
            corrected_text = service.correct_transcript(
                result.get('text', ''),
                corrections
            )
            print(f"\nCorrected Text: {corrected_text}")
        
        print("="*60 + "\n")
        
        return result
        
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return None


def batch_transcribe_example(audio_directory: str, output_directory: str):
    """
    Example of batch processing multiple audio files
    
    Args:
        audio_directory: Directory containing audio files
        output_directory: Directory to save transcripts
    """
    audio_dir = Path(audio_directory)
    output_dir = Path(output_directory)
    output_dir.mkdir(exist_ok=True)
    
    # Get all audio files
    audio_files = []
    for ext in Config.SUPPORTED_FORMATS:
        audio_files.extend(audio_dir.glob(f'*{ext}'))
    
    logger.info(f"Found {len(audio_files)} audio files to process")
    
    for audio_file in audio_files:
        logger.info(f"\nProcessing: {audio_file.name}")
        
        result = transcribe_audio_example(str(audio_file))
        
        if result and result.get('success'):
            # Save transcript
            output_file = output_dir / f"{audio_file.stem}.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(result.get('text', ''))
            
            logger.info(f"Saved transcript to: {output_file}")


if __name__ == '__main__':
    # Example 1: Single file transcription
    # transcribe_audio_example('path/to/your/audio.mp3')
    
    # Example 2: Batch processing
    # batch_transcribe_example('sample_audio', 'output')
    
    print("This is an example script.")
    print("Edit the file to uncomment and customize the examples above.")
    print("\nYou can also use main.py for command-line transcription:")
    print("  python main.py audio.mp3")
