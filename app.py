"""
Flask API for Speech-to-Text Utility
Provides REST endpoints for the React frontend
"""
import os
import json
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import logging

from config import Config
from audio_handler import AudioHandler
from speech_service import SpeechToTextService
from logger_util import setup_logger

# Initialize Flask app
app = Flask(__name__, static_folder='frontend/build', static_url_path='')
CORS(app)  # Enable CORS for React frontend

# Setup logging
logger = setup_logger(name='FlaskAPI', log_level='INFO', console_output=True)

# Configuration
UPLOAD_FOLDER = Path('uploads')
UPLOAD_FOLDER.mkdir(exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 26 * 1024 * 1024  # 26 MB max file size

# Initialize services
Config.create_directories()
audio_handler = AudioHandler(Config.SUPPORTED_FORMATS)


@app.route('/')
def serve():
    """Serve React frontend"""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        Config.validate()
        return jsonify({
            'status': 'healthy',
            'message': 'API is running',
            'config_valid': True
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'message': str(e),
            'config_valid': False
        }), 500


@app.route('/api/config', methods=['GET'])
def get_config():
    """Get configuration information"""
    return jsonify({
        'supported_formats': Config.SUPPORTED_FORMATS,
        'max_file_size_mb': Config.MAX_FILE_SIZE_MB,
        'confidence_threshold': Config.CONFIDENCE_THRESHOLD,
        'max_retries': Config.MAX_RETRIES
    }), 200


@app.route('/api/transcribe', methods=['POST'])
def transcribe():
    """
    Transcribe audio file
    
    Expected form data:
    - file: Audio file
    - language: Optional language code
    - prompt: Optional context prompt
    - format: Optional response format (default: verbose_json)
    - confidence_threshold: Optional confidence threshold
    """
    try:
        # Validate configuration
        Config.validate()
        
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No file provided'
            }), 400
        
        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        # Get optional parameters
        language = request.form.get('language', None)
        prompt = request.form.get('prompt', None)
        response_format = request.form.get('format', 'verbose_json')
        confidence_threshold = float(request.form.get('confidence_threshold', Config.CONFIDENCE_THRESHOLD))
        
        # Secure filename and save
        filename = secure_filename(file.filename)
        filepath = app.config['UPLOAD_FOLDER'] / filename
        file.save(str(filepath))
        
        logger.info(f"Processing file: {filename}")
        
        # Validate audio file
        try:
            audio_handler.validate_audio_file(str(filepath))
        except Exception as e:
            # Clean up uploaded file
            if filepath.exists():
                filepath.unlink()
            return jsonify({
                'success': False,
                'error': f'Invalid audio file: {str(e)}'
            }), 400
        
        # Get file info
        file_info = audio_handler.get_file_info(str(filepath))
        
        # Check file size
        is_within_limit, size_mb = audio_handler.check_file_size(
            str(filepath),
            Config.MAX_FILE_SIZE_MB
        )
        
        if not is_within_limit:
            # Clean up uploaded file
            if filepath.exists():
                filepath.unlink()
            return jsonify({
                'success': False,
                'error': f'File size ({size_mb:.2f} MB) exceeds limit ({Config.MAX_FILE_SIZE_MB} MB)'
            }), 400
        
        # Initialize speech service
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME,
            api_version=Config.AZURE_API_VERSION,
            max_retries=Config.MAX_RETRIES,
            retry_delay=Config.RETRY_DELAY
        )
        
        # Transcribe audio
        logger.info(f"Transcribing: {filename}")
        result = service.transcribe_audio(
            audio_file_path=str(filepath),
            language=language if language else None,
            prompt=prompt if prompt else None,
            response_format=response_format
        )
        
        # Clean up uploaded file
        if filepath.exists():
            filepath.unlink()
        
        if not result.get('success', False):
            return jsonify(result), 500
        
        # Validate transcript
        validation = service.validate_transcript(
            transcript=result.get('text', ''),
            confidence=result.get('avg_confidence'),
            confidence_threshold=confidence_threshold
        )
        
        result['validation'] = validation
        result['file_info'] = file_info
        
        logger.info(f"Transcription successful for: {filename}")
        return jsonify(result), 200
        
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        return jsonify({
            'success': False,
            'error': f'Configuration error: {str(e)}'
        }), 500
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500


@app.route('/api/validate', methods=['POST'])
def validate_transcript():
    """
    Validate a transcript
    
    Expected JSON data:
    - transcript: Text to validate
    - confidence: Optional confidence score
    - confidence_threshold: Optional threshold
    """
    try:
        data = request.get_json()
        
        if not data or 'transcript' not in data:
            return jsonify({
                'success': False,
                'error': 'No transcript provided'
            }), 400
        
        transcript = data['transcript']
        confidence = data.get('confidence', None)
        confidence_threshold = float(data.get('confidence_threshold', Config.CONFIDENCE_THRESHOLD))
        
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME
        )
        
        validation = service.validate_transcript(
            transcript=transcript,
            confidence=confidence,
            confidence_threshold=confidence_threshold
        )
        
        return jsonify({
            'success': True,
            'validation': validation
        }), 200
        
    except Exception as e:
        logger.error(f"Validation error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/correct', methods=['POST'])
def correct_transcript():
    """
    Apply corrections to a transcript
    
    Expected JSON data:
    - transcript: Original transcript
    - corrections: Dictionary of {wrong: correct} replacements
    """
    try:
        data = request.get_json()
        
        if not data or 'transcript' not in data:
            return jsonify({
                'success': False,
                'error': 'No transcript provided'
            }), 400
        
        transcript = data['transcript']
        corrections = data.get('corrections', {})
        
        service = SpeechToTextService(
            api_key=Config.AZURE_OPENAI_API_KEY,
            endpoint=Config.AZURE_OPENAI_ENDPOINT,
            deployment_name=Config.AZURE_DEPLOYMENT_NAME
        )
        
        corrected = service.correct_transcript(transcript, corrections)
        
        return jsonify({
            'success': True,
            'corrected_transcript': corrected,
            'corrections_applied': len(corrections)
        }), 200
        
    except Exception as e:
        logger.error(f"Correction error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    return jsonify({
        'success': False,
        'error': f'File too large. Maximum size is {Config.MAX_FILE_SIZE_MB} MB'
    }), 413


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return send_from_directory(app.static_folder, 'index.html')


if __name__ == '__main__':
    # Create necessary directories
    Config.create_directories()
    
    # Log startup
    logger.info("="*60)
    logger.info("Speech-to-Text API Server Starting")
    logger.info("="*60)
    logger.info(f"Supported formats: {', '.join(Config.SUPPORTED_FORMATS)}")
    logger.info(f"Max file size: {Config.MAX_FILE_SIZE_MB} MB")
    logger.info(f"Max retries: {Config.MAX_RETRIES}")
    logger.info("="*60)
    
    # Run Flask app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=False  # Disable reloader to avoid import issues
    )
