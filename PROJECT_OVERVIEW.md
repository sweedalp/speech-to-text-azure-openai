# Project Overview

## Speech-to-Text Utility Implementation

This project is a comprehensive Speech-to-Text utility powered by Azure OpenAI's Whisper API.

### Core Features (As shown in screenshot)

✅ **Working with multi-modal inputs:**
   - Audio file format handling
   - API reliability and retry logic
   - Confidence score interpretation
   - Transcript validation and correction

### File Summary

| File | Purpose | Lines | Key Components |
|------|---------|-------|----------------|
| `main.py` | Entry point | ~250 | CLI interface, workflow orchestration |
| `config.py` | Configuration | ~70 | Environment variables, validation |
| `audio_handler.py` | Audio processing | ~120 | Format validation, file checks |
| `speech_service.py` | Core service | ~280 | API calls, retry logic, validation |
| `logger_util.py` | Logging | ~60 | Logger setup and configuration |
| `test_*.py` | Tests | ~350 | Comprehensive test coverage |

### Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run transcription:**
   ```bash
   python main.py your_audio.mp3
   ```

3. **With options:**
   ```bash
   python main.py audio.mp3 --language en --output transcript.txt
   ```

### Architecture

```
┌─────────────────┐
│    main.py      │  ← Entry point
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐  ┌──▼────────────┐
│Config│  │ AudioHandler  │
└──────┘  └───┬───────────┘
              │
         ┌────▼──────────────┐
         │ SpeechService     │
         └────┬──────────────┘
              │
         ┌────▼──────────────┐
         │ Azure OpenAI API  │
         └───────────────────┘
```

### Key Capabilities

1. **Multi-format Support**: WAV, MP3, M4A, FLAC, OGG, WebM
2. **Retry Logic**: Exponential backoff, 3 attempts default
3. **Confidence Scoring**: Segment-level and average scores
4. **Validation**: Empty check, confidence threshold, length validation
5. **Correction**: Manual word replacement support

### Documentation

- `README.md` - Complete project documentation
- `USAGE_GUIDE.md` - Detailed usage instructions and examples
- This file - Project overview and quick reference

### Testing

```bash
# Run all tests
pytest

# With coverage
pytest --cov=. --cov-report=html
```

Test coverage includes:
- Unit tests for each module
- Integration tests for workflow
- Mock API responses
- Error handling scenarios

### Configuration

Already configured in `.env`:
- Azure OpenAI API Key: ✅ Set
- Endpoint: ✅ Set
- Deployment: ✅ Set (gpt-4.1)

### Next Steps

1. Test with a sample audio file
2. Review the USAGE_GUIDE.md for examples
3. Customize prompts for your use case
4. Run tests to ensure everything works
5. Process your audio files!

---

**Status**: ✅ Fully implemented and ready to use!
