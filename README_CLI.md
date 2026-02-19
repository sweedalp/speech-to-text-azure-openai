# Speech-to-Text Utility

A robust application for converting speech from audio files to text using Azure OpenAI's Whisper API. Available in two versions:
- **🖥️ CLI Tool** - Command-line interface for batch processing
- **🌐 Web App** - Beautiful React frontend with Flask API backend

## 🚀 Choose Your Interface

### Web Application (Recommended for Most Users)
Modern, responsive web interface with drag & drop, real-time progress, and beautiful UI.

👉 **[Quick Start Guide](QUICKSTART.md)** | **[Full Web Docs](FRONTEND_README.md)**

### Command-Line Tool
Powerful CLI for automation, scripting, and batch processing.

👉 **Continue reading below for CLI documentation**

---

## Features

### 🎵 **Multi-Modal Audio Input Support**
- Supports multiple audio formats: WAV, MP3, M4A, FLAC, OGG, WebM
- Automatic format validation
- File size checking and optimization

### 🔄 **API Reliability & Retry Logic**
- Automatic retry mechanism with exponential backoff
- Handles rate limiting gracefully
- Connection error recovery
- Configurable retry attempts and delays

### 📊 **Confidence Score Interpretation**
- Detailed confidence scoring for transcriptions
- Segment-level confidence analysis
- Average confidence calculation
- Customizable confidence thresholds

### ✅ **Transcript Validation & Correction**
- Automatic transcript validation
- Quality checks (empty, too short, low confidence)
- Manual correction capability
- Detailed validation reports

## Project Structure

```
Speech_To_Text/
├── main.py                    # Main entry point
├── config.py                  # Configuration management
├── audio_handler.py           # Audio file handling
├── speech_service.py          # Speech-to-text service
├── logger_util.py             # Logging utilities
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in git)
├── .env.example              # Example environment file
├── .gitignore                # Git ignore rules
├── README.md                 # This file
├── test_audio_handler.py     # Audio handler tests
├── test_speech_service.py    # Service tests
├── test_integration.py       # Integration tests
├── output/                   # Output directory (auto-created)
└── logs/                     # Log files (auto-created)
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Azure OpenAI account with Whisper API access
- pip package manager

### Setup

1. **Clone or download this project**
   ```bash
   cd c:\Users\HP\Downloads\python_projects\Speech_To_Text
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file with your Azure OpenAI credentials:
   ```
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
   AZURE_DEPLOYMENT_NAME=whisper
   ```

## Usage

### Basic Usage

```bash
# Transcribe an audio file
python main.py path/to/audio.mp3
```

### Advanced Options

```bash
# Specify language
python main.py audio.mp3 --language en

# Save to file
python main.py audio.mp3 --output transcript.txt

# Get JSON output with metadata
python main.py audio.mp3 --format json --output result.json

# With custom prompt for better context
python main.py audio.mp3 --prompt "Medical consultation recording"

# Skip validation
python main.py audio.mp3 --no-validate

# Custom confidence threshold
python main.py audio.mp3 --confidence-threshold 0.8

# Verbose logging
python main.py audio.mp3 --log-level DEBUG
```

### Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `audio_file` | Path to audio file (required) | - |
| `-l, --language` | Language code (e.g., en, es, fr) | Auto-detect |
| `-p, --prompt` | Context prompt for transcription | None |
| `-f, --format` | Output format (text, json, verbose_json, srt, vtt) | verbose_json |
| `-o, --output` | Output file path | Console output |
| `--confidence-threshold` | Minimum confidence threshold | 0.7 |
| `--log-level` | Logging level (DEBUG, INFO, WARNING, ERROR) | INFO |
| `--no-validate` | Skip transcript validation | False |

### Output Formats

1. **text**: Plain text transcription
2. **json**: JSON with basic metadata
3. **verbose_json**: Detailed JSON with segments and confidence
4. **srt**: SubRip subtitle format
5. **vtt**: WebVTT subtitle format

### Example Workflows

#### 1. Quick Transcription
```bash
python main.py interview.mp3
```

#### 2. Medical Transcription with High Accuracy
```bash
python main.py medical_recording.wav \
    --language en \
    --prompt "Medical consultation between doctor and patient" \
    --confidence-threshold 0.9 \
    --output medical_transcript.txt
```

#### 3. Generate Subtitles
```bash
python main.py video_audio.mp3 \
    --format srt \
    --output subtitles.srt
```

#### 4. Batch Processing with JSON Output
```bash
python main.py lecture1.mp3 --format json --output lecture1.json
python main.py lecture2.mp3 --format json --output lecture2.json
```

## Testing

Run the test suite:

```bash
# Install test dependencies (if not already installed)
pip install pytest pytest-cov pytest-mock

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest test_audio_handler.py

# Verbose output
pytest -v
```

## Module Overview

### `main.py`
Entry point for the application. Handles command-line arguments, orchestrates the transcription workflow, and manages output.

### `config.py`
Configuration management using environment variables. Validates settings and manages application constants.

### `audio_handler.py`
Audio file validation and preprocessing:
- Format validation
- File size checks
- File information extraction
- API preparation

### `speech_service.py`
Core transcription service:
- Azure OpenAI Whisper API integration
- Retry logic with exponential backoff
- Confidence score calculation
- Transcript validation and correction

### `logger_util.py`
Logging configuration:
- Console and file logging
- Timestamped log files
- Configurable log levels

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | Yes |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | Yes |
| `AZURE_DEPLOYMENT_NAME` | Deployment/model name | Yes |
| `AZURE_API_VERSION` | API version | No (default: 2024-02-01) |
| `MAX_RETRIES` | Maximum retry attempts | No (default: 3) |
| `RETRY_DELAY` | Delay between retries (seconds) | No (default: 2) |
| `CONFIDENCE_THRESHOLD` | Minimum confidence score | No (default: 0.7) |

### Supported Audio Formats

- `.wav` - Waveform Audio File Format
- `.mp3` - MPEG Audio Layer 3
- `.m4a` - MPEG-4 Audio
- `.flac` - Free Lossless Audio Codec
- `.ogg` - Ogg Vorbis
- `.webm` - WebM Audio

### File Size Limits

- Maximum file size: 25 MB (Azure OpenAI Whisper limit)
- For larger files, consider splitting them into chunks

## Error Handling

The utility provides comprehensive error handling:

- **File Errors**: Missing files, wrong formats, empty files
- **API Errors**: Connection issues, rate limiting, authentication
- **Validation Errors**: Low confidence, empty transcripts
- **Configuration Errors**: Missing credentials, invalid settings

All errors are logged with detailed information for troubleshooting.

## Logging

Logs are stored in the `logs/` directory with timestamps:
- Format: `speech_to_text_YYYYMMDD_HHMMSS.log`
- Includes both console and file output
- Configurable log levels

## Best Practices

1. **Use appropriate prompts** for better context and accuracy
2. **Specify language** when known (improves speed and accuracy)
3. **Check file size** before processing large files
4. **Review confidence scores** for quality assurance
5. **Enable validation** to catch potential issues
6. **Use verbose_json format** for maximum information

## Troubleshooting

### Common Issues

**Issue**: "Configuration errors: AZURE_OPENAI_API_KEY is not set"
- **Solution**: Ensure `.env` file exists with proper credentials

**Issue**: "Unsupported audio format"
- **Solution**: Convert audio to supported format (WAV, MP3, etc.)

**Issue**: "File size exceeds limit"
- **Solution**: Split large files or compress audio

**Issue**: "Rate limit error"
- **Solution**: Utility will automatically retry with backoff

**Issue**: "Low confidence score"
- **Solution**: Check audio quality, add context prompt, specify language

## Contributing

To extend this project:

1. Add new audio format support in `audio_handler.py`
2. Enhance validation logic in `speech_service.py`
3. Add new output formats in `main.py`
4. Write tests for new features

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check logs in `logs/` directory
2. Review error messages in console output
3. Verify Azure OpenAI credentials and quotas
4. Test with small audio files first

## Version History

- **v1.0.0** (2026-02-19): Initial release
  - Multi-format audio support
  - Retry logic implementation
  - Confidence scoring
  - Transcript validation

## Acknowledgments

- Azure OpenAI for Whisper API
- OpenAI for the Whisper model
- Python community for excellent libraries

---

**Note**: Keep your API credentials secure and never commit `.env` file to version control.
