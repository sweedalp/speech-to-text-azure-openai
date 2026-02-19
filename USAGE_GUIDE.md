# Speech-to-Text Utility - Quick Start Guide

## What This Project Does

This Speech-to-Text utility converts audio recordings into text using Azure OpenAI's powerful Whisper API. It's designed to be robust, reliable, and easy to use.

## Key Capabilities

### 1. **Audio File Format Handling**
The utility supports multiple audio formats out of the box:
- **WAV** - Uncompressed, high quality
- **MP3** - Compressed, common format
- **M4A** - Apple/iTunes format
- **FLAC** - Lossless compression
- **OGG** - Open-source format
- **WebM** - Web-optimized format

The audio handler automatically validates:
- File existence
- Format compatibility
- File size (max 25 MB per Azure limits)
- Empty file detection

### 2. **API Reliability and Retry Logic**
Network issues happen. This utility handles them gracefully:
- **Automatic Retries**: Up to 3 attempts by default
- **Exponential Backoff**: Increasing wait times between retries
- **Error Categorization**: Different handling for different error types
  - Rate limiting: Wait and retry
  - Connection errors: Immediate retry
  - Invalid format: Fail fast (no retry)

### 3. **Confidence Score Interpretation**
Know how reliable your transcription is:
- **Segment-level scores**: Confidence for each part of audio
- **Average confidence**: Overall quality metric
- **Three levels**: High (≥90%), Medium (70-89%), Low (<70%)
- **Customizable threshold**: Set your own quality bar

### 4. **Transcript Validation and Correction**
Ensure transcript quality:
- **Automatic validation**:
  - Empty transcript detection
  - Confidence threshold checking
  - Length validation (too short might indicate issues)
- **Manual correction**: Apply custom word replacements
- **Detailed reports**: Know exactly what issues exist

## How to Use

### Step 1: Install Dependencies

```bash
# Activate virtual environment (if using one)
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### Step 2: Basic Transcription

```bash
# Simple transcription (prints to console)
python main.py your_audio.mp3
```

**Output Example:**
```
==========================================================
TRANSCRIPTION RESULT
==========================================================
This is the transcribed text from your audio file.
It will include all spoken words with proper punctuation.
==========================================================
```

### Step 3: Save to File

```bash
# Save plain text
python main.py your_audio.mp3 --output transcript.txt

# Save as JSON with metadata
python main.py your_audio.mp3 --format json --output result.json
```

### Step 4: Improve Accuracy

```bash
# Specify language (faster and more accurate)
python main.py your_audio.mp3 --language en

# Add context with a prompt
python main.py interview.mp3 --prompt "Interview about technology and AI"

# Set higher confidence threshold
python main.py important_meeting.wav --confidence-threshold 0.9
```

## Understanding the Output

### Console Output
When you run the utility, you'll see:
```
============================================================
Speech-to-Text Utility Started
============================================================
Validating configuration...
✓ Configuration validated
Initializing audio handler...
Validating audio file: my_audio.mp3
✓ Audio file valid: my_audio.mp3 (2.45 MB)
✓ Service initialized
Starting transcription...
  - Language: auto-detect
  - Format: verbose_json
  - Prompt: none
✓ Transcription successful (attempt 1)
Validating transcript...
  - Valid: True
  - Word count: 156
  - Confidence: High
  - Score: 94.50%
✓ Output saved to: transcript.txt
============================================================
Speech-to-Text Utility Completed Successfully
============================================================
```

### JSON Output Format
When using `--format json` or `--format verbose_json`:
```json
{
  "text": "Full transcription text here...",
  "language": "en",
  "duration": 45.3,
  "attempts": 1,
  "success": true,
  "avg_confidence": 0.945,
  "segments": [
    {
      "id": 0,
      "start": 0.0,
      "end": 5.2,
      "text": "Hello, this is the first segment.",
      "confidence": 0.95
    }
  ],
  "validation": {
    "is_valid": true,
    "confidence": 0.945,
    "confidence_level": "High",
    "word_count": 156,
    "char_count": 890,
    "issues": []
  }
}
```

## Common Use Cases

### 1. Meeting Transcription
```bash
python main.py meeting_2024.mp3 \
    --prompt "Business meeting about Q1 results" \
    --output meeting_transcript.txt \
    --confidence-threshold 0.8
```

### 2. Interview Processing
```bash
python main.py interview.wav \
    --language en \
    --prompt "Interview with software engineer" \
    --format verbose_json \
    --output interview.json
```

### 3. Generate Video Subtitles
```bash
python main.py video_audio.mp3 \
    --format srt \
    --output video_subtitles.srt
```

### 4. Medical/Legal Transcription (High Accuracy)
```bash
python main.py consultation.wav \
    --language en \
    --prompt "Medical consultation recording" \
    --confidence-threshold 0.95 \
    --output consultation.txt \
    --log-level DEBUG
```

### 5. Batch Processing Multiple Files
```bash
# Create a simple batch script
for file in audio_folder/*.mp3; do
    python main.py "$file" --output "transcripts/$(basename $file .mp3).txt"
done
```

## Understanding Confidence Scores

Confidence scores tell you how certain the AI is about the transcription:

- **High (90-100%)**: Excellent quality
  - Clear audio
  - Minimal background noise
  - Standard accent/pronunciation
  - **Action**: Use as-is

- **Medium (70-89%)**: Good quality
  - Some minor issues
  - Slight background noise
  - Accents present
  - **Action**: Spot-check important sections

- **Low (<70%)**: Questionable quality
  - Poor audio quality
  - Heavy background noise
  - Multiple speakers
  - Technical issues
  - **Action**: Manual review recommended

## Troubleshooting Guide

### Problem: Transcription fails immediately
**Possible Causes:**
- Invalid audio format
- Corrupted file
- File too large (>25 MB)

**Solutions:**
- Check file format (should be WAV, MP3, etc.)
- Try with a different audio file
- Compress or split large files

### Problem: Low confidence scores
**Possible Causes:**
- Poor audio quality
- Background noise
- Multiple overlapping speakers
- Unclear pronunciation

**Solutions:**
- Use `--prompt` to provide context
- Specify `--language` if known
- Clean up audio file before processing
- Record in better conditions next time

### Problem: Empty or very short transcription
**Possible Causes:**
- No speech in audio
- Volume too low
- Wrong part of audio file

**Solutions:**
- Check that audio actually contains speech
- Increase audio volume
- Verify audio file plays correctly

### Problem: Rate limit errors
**Possible Causes:**
- Too many requests in short time
- Azure OpenAI quota reached

**Solutions:**
- Wait a few minutes
- Utility will automatically retry
- Check Azure OpenAI usage dashboard
- Upgrade Azure plan if needed

## Project Architecture

### Data Flow
```
Audio File → Audio Handler → Speech Service → Azure OpenAI API
                ↓                  ↓              ↓
            Validation         Retry Logic    Transcription
                ↓                  ↓              ↓
           File Info          Error Handling  Confidence
                ↓                  ↓              ↓
            Main.py ← Formatted Output ← Validation
                ↓
        Console/File Output
```

### Key Components

1. **config.py**: Manages all settings and environment variables
2. **audio_handler.py**: Validates and prepares audio files
3. **speech_service.py**: Handles API communication and retries
4. **main.py**: Orchestrates the entire workflow
5. **logger_util.py**: Provides detailed logging

## Testing Your Implementation

Run the test suite to ensure everything works:

```bash
# Run all tests
pytest

# Run with detailed output
pytest -v

# Check test coverage
pytest --cov=. --cov-report=html
```

Tests cover:
- Audio format validation
- File size checking
- API retry logic
- Confidence score interpretation
- Transcript validation
- Error handling

## Log Files

Every run creates a log file in `logs/` directory:
- Format: `speech_to_text_20260219_143022.log`
- Contains detailed execution information
- Useful for debugging issues
- Review when transcription fails

## Best Practices

1. **Always specify language when known** - Faster and more accurate
2. **Use prompts for technical content** - Helps with jargon and special terms
3. **Test with small files first** - Verify setup before processing large batches
4. **Check confidence scores** - Low scores need manual review
5. **Keep audio quality high** - Better input = better output
6. **Monitor API usage** - Stay within Azure quotas
7. **Backup original audio** - Keep originals in case you need to reprocess

## Next Steps

Now that you understand the project:

1. **Try the basic examples** above with your audio files
2. **Experiment with different formats** and options
3. **Check the logs** to understand what's happening
4. **Review confidence scores** to gauge quality
5. **Customize for your needs** - add specific prompts or corrections

---

**Happy transcribing! 🎤→📝**
