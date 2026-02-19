"""
Speech-to-Text Utility - Main Entry Point

This application converts speech from audio files to text using Azure OpenAI Whisper API.
It includes features for:
- Multi-format audio file handling
- API reliability with retry logic
- Confidence score interpretation
- Transcript validation and correction
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from config import Config
from audio_handler import AudioHandler
from speech_service import SpeechToTextService
from logger_util import setup_logger, get_log_filename


def main():
    """Main entry point for the Speech-to-Text utility"""
    
    # Setup argument parser
    parser = argparse.ArgumentParser(
        description='Speech-to-Text Utility using Azure OpenAI Whisper API',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic transcription
  python main.py audio.mp3
  
  # With language specification
  python main.py audio.mp3 --language en
  
  # Save to specific output file
  python main.py audio.mp3 --output transcript.txt
  
  # Get JSON output with metadata
  python main.py audio.mp3 --format json --output result.json
  
  # With custom prompt for context
  python main.py audio.mp3 --prompt "Medical consultation recording"
        """
    )
    
    parser.add_argument(
        'audio_file',
        type=str,
        help='Path to the audio file to transcribe'
    )
    
    parser.add_argument(
        '-l', '--language',
        type=str,
        default=None,
        help='Language code (e.g., en, es, fr). Optional - will auto-detect if not specified'
    )
    
    parser.add_argument(
        '-p', '--prompt',
        type=str,
        default=None,
        help='Optional prompt to guide transcription (provide context)'
    )
    
    parser.add_argument(
        '-f', '--format',
        type=str,
        choices=['text', 'json', 'verbose_json', 'srt', 'vtt'],
        default='verbose_json',
        help='Output format (default: verbose_json)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='Output file path. If not specified, prints to console'
    )
    
    parser.add_argument(
        '--confidence-threshold',
        type=float,
        default=None,
        help=f'Confidence threshold for validation (default: {Config.CONFIDENCE_THRESHOLD})'
    )
    
    parser.add_argument(
        '--log-level',
        type=str,
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
        default='INFO',
        help='Logging level (default: INFO)'
    )
    
    parser.add_argument(
        '--no-validate',
        action='store_true',
        help='Skip transcript validation'
    )
    
    args = parser.parse_args()
    
    # Setup logging
    Config.create_directories()
    log_file = Config.LOG_DIR / get_log_filename()
    logger = setup_logger(
        name='SpeechToText',
        log_level=args.log_level,
        log_file=str(log_file),
        console_output=True
    )
    
    logger.info("="*60)
    logger.info("Speech-to-Text Utility Started")
    logger.info("="*60)
    
    try:
        # Validate configuration
        logger.info("Validating configuration...")
        Config.validate()
        logger.info("✓ Configuration validated")
        
        # Initialize audio handler
        logger.info("Initializing audio handler...")
        audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)
        
        # Validate audio file
        logger.info(f"Validating audio file: {args.audio_file}")
        audio_handler.validate_audio_file(args.audio_file)
        
        # Get file info
        file_info = audio_handler.get_file_info(args.audio_file)
        logger.info(f"✓ Audio file valid: {file_info['name']} ({file_info['size_mb']:.2f} MB)")
        
        # Check file size
        is_within_limit, size_mb = audio_handler.check_file_size(
            args.audio_file,
            Config.MAX_FILE_SIZE_MB
        )
        if not is_within_limit:
            logger.warning(
                f"File size ({size_mb:.2f} MB) exceeds recommended limit "
                f"({Config.MAX_FILE_SIZE_MB} MB). Processing may fail."
            )
        
        # Initialize speech-to-text service
        logger.info("Initializing speech-to-text service...")
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME,
            api_version=Config.AZURE_API_VERSION,
            max_retries=Config.MAX_RETRIES,
            retry_delay=Config.RETRY_DELAY
        )
        logger.info("✓ Service initialized")
        
        # Transcribe audio
        logger.info("Starting transcription...")
        logger.info(f"  - Language: {args.language or 'auto-detect'}")
        logger.info(f"  - Format: {args.format}")
        logger.info(f"  - Prompt: {args.prompt or 'none'}")
        
        result = service.transcribe_audio(
            audio_file_path=args.audio_file,
            language=args.language,
            prompt=args.prompt,
            response_format=args.format
        )
        
        if not result.get('success', False):
            logger.error(f"Transcription failed: {result.get('error')}")
            logger.error(f"Failed after {result.get('attempts')} attempts")
            sys.exit(1)
        
        logger.info(f"✓ Transcription successful (attempt {result['attempts']})")
        
        # Validate transcript if requested
        if not args.no_validate and args.format in ['verbose_json', 'json', 'text']:
            logger.info("Validating transcript...")
            confidence_threshold = args.confidence_threshold or Config.CONFIDENCE_THRESHOLD
            
            validation = service.validate_transcript(
                transcript=result.get('text', ''),
                confidence=result.get('avg_confidence'),
                confidence_threshold=confidence_threshold
            )
            
            logger.info(f"  - Valid: {validation['is_valid']}")
            logger.info(f"  - Word count: {validation['word_count']}")
            logger.info(f"  - Confidence: {validation.get('confidence_level', 'Unknown')}")
            
            if validation.get('confidence') is not None:
                logger.info(f"  - Score: {validation['confidence']:.2%}")
            
            if not validation['is_valid']:
                logger.warning("Validation issues:")
                for issue in validation['issues']:
                    logger.warning(f"  - {issue}")
            
            result['validation'] = validation
        
        # Prepare output
        if args.format == 'text':
            output_content = result.get('text', '')
        elif args.format in ['verbose_json', 'json']:
            output_content = json.dumps(result, indent=2, ensure_ascii=False)
        else:  # srt, vtt
            output_content = result.get('text', '')
        
        # Save or print output
        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(output_content)
            
            logger.info(f"✓ Output saved to: {output_path}")
        else:
            print("\n" + "="*60)
            print("TRANSCRIPTION RESULT")
            print("="*60)
            print(output_content)
            print("="*60 + "\n")
        
        logger.info("="*60)
        logger.info("Speech-to-Text Utility Completed Successfully")
        logger.info("="*60)
        
    except FileNotFoundError as e:
        logger.error(f"File error: {e}")
        sys.exit(1)
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        sys.exit(1)
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
