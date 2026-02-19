# 🎤 Speech-to-Text Utility

<div align="center">

![Speech to Text](https://img.shields.io/badge/Speech--to--Text-Azure%20OpenAI-blue?style=for-the-badge)
![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.3-38B2AC?style=for-the-badge&logo=tailwind-css)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python)

**A modern, full-stack web application for converting audio files to text using Azure OpenAI Whisper API**

[🚀 Features](#-features) • [📦 Installation](#-installation) • [🎯 Usage](#-usage) • [📚 Documentation](#-documentation) • [🤝 Contributing](#-contributing)

</div>

---

## 🌟 Overview

A robust, production-ready Speech-to-Text utility with both CLI and beautiful web interface. Built with React, Tailwind CSS, Flask, and Azure OpenAI Whisper API. Features automatic retry logic, confidence scoring, transcript validation, and responsive design.

### ✨ Key Features

- 🎨 **Beautiful Web UI** - Modern, gradient-based design with Tailwind CSS
- 📱 **Fully Responsive** - Works seamlessly on desktop, tablet, and mobile
- 🎯 **Drag & Drop** - Intuitive file upload with real-time progress
- 🔄 **Auto-Retry Logic** - Handles API failures with exponential backoff
- 📊 **Confidence Scoring** - Quality metrics and validation for transcripts
- 🎵 **Multi-Format Support** - WAV, MP3, M4A, FLAC, OGG, WebM
- ⚙️ **Advanced Settings** - Language selection, context prompts, format options
- 💻 **CLI Tool** - Command-line interface for automation
- 🔐 **Secure** - Environment-based configuration, CORS enabled
- 📝 **Comprehensive Logging** - Detailed request/response tracking

## 🎬 Demo

### Web Interface
![Web Interface](https://via.placeholder.com/800x450/667eea/ffffff?text=Beautiful+Speech-to-Text+Web+Interface)

### Features Showcase
- ✅ Real-time upload progress tracking
- ✅ Animated loading indicators
- ✅ Color-coded confidence badges
- ✅ Editable transcripts with copy/download
- ✅ Timestamped segment view
- ✅ Context-aware prompts

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          React Frontend (Port 3000)         │
│  ┌─────────────────────────────────────┐   │
│  │  Components:                        │   │
│  │  - FileUpload (Drag & Drop)         │   │
│  │  - AdvancedSettings                 │   │
│  │  - LoadingIndicator                 │   │
│  │  - TranscriptResult                 │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │ Axios API Calls
                   ▼
┌─────────────────────────────────────────────┐
│          Flask API (Port 5000)              │
│  • RESTful Endpoints                        │
│  • File Validation                          │
│  • Automatic Retry Logic                    │
│  • Confidence Scoring                       │
└──────────────────┬──────────────────────────┘
                   ▼
┌─────────────────────────────────────────────┐
│         Azure OpenAI Whisper API            │
└─────────────────────────────────────────────┘
```

## 📦 Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- Azure OpenAI account with Whisper API access
- npm or yarn

### Quick Start

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/Speech-To-Text.git
cd Speech-To-Text

# Backend Setup
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

pip install -r requirements_api.txt

# Frontend Setup
cd frontend
npm install
cd ..

# Configure Environment
# Copy .env.example to .env and add your Azure OpenAI credentials
cp .env.example .env
# Edit .env with your credentials
```

### Environment Configuration

Create a `.env` file in the project root:

```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=your_endpoint_here
AZURE_DEPLOYMENT_NAME=whisper  # Your Whisper deployment name

# Optional Settings
MAX_RETRIES=3
RETRY_DELAY=2
CONFIDENCE_THRESHOLD=0.7
```

## 🚀 Running the Application

### Development Mode

**Option 1: Automated Start**
```bash
.\start_dev.ps1  # Windows
```

**Option 2: Manual Start**

Terminal 1 (Backend):
```bash
cd Speech-To-Text
.\venv\Scripts\activate
python app.py
```

Terminal 2 (Frontend):
```bash
cd Speech-To-Text/frontend
npm run dev
```

### Access the Application

- **Web Interface**: http://localhost:3000
- **API Backend**: http://localhost:5000
- **Health Check**: http://localhost:5000/api/health

### Production Build

```bash
# Build frontend
cd frontend
npm run build

# Run with production server
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🎯 Usage

### Web Interface

1. **Upload Audio**: Drag & drop or click to select an audio file
2. **Configure (Optional)**: 
   - Set language code (e.g., "en", "es")
   - Add context prompt for better accuracy
   - Choose output format
   - Adjust confidence threshold
3. **Transcribe**: Click the "Transcribe Audio" button
4. **Review**: Check transcript, confidence scores, and segments
5. **Export**: Copy to clipboard or download as .txt file

### CLI Tool

```bash
# Basic transcription
python main.py audio.mp3

# With options
python main.py audio.mp3 --language en --output transcript.txt

# Advanced usage
python main.py audio.mp3 \
  --language en \
  --prompt "Medical consultation recording" \
  --format json \
  --confidence-threshold 0.9 \
  --output result.json
```

### API Endpoints

#### GET `/api/health`
Health check and configuration validation

#### GET `/api/config`
Get supported formats and limits

#### POST `/api/transcribe`
Transcribe audio file
```json
{
  "file": "audio_file",
  "language": "en",
  "prompt": "Context for transcription",
  "format": "verbose_json",
  "confidence_threshold": 0.7
}
```

## 📁 Project Structure

```
Speech_To_Text/
├── app.py                      # Flask API server
├── main.py                     # CLI entry point
├── config.py                   # Configuration management
├── audio_handler.py            # Audio processing
├── speech_service.py           # Azure OpenAI integration
├── logger_util.py              # Logging utilities
├── requirements_api.txt        # Python dependencies
├── .env.example               # Environment template
├── frontend/                  # React application
│   ├── src/
│   │   ├── App.jsx           # Main component
│   │   ├── components/       # UI components
│   │   └── services/         # API client
│   ├── package.json
│   └── tailwind.config.js
├── tests/                     # Test files
└── docs/                      # Documentation
```

## 📚 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get started in 3 minutes
- **[Frontend Guide](FRONTEND_README.md)** - Complete web app documentation
- **[Setup Guide](SETUP_GUIDE.md)** - Detailed installation instructions
- **[Usage Guide](USAGE_GUIDE.md)** - Comprehensive usage examples
- **[API Documentation](FRONTEND_README.md#-api-endpoints)** - REST API reference

## 🎨 Features in Detail

### Multi-Format Audio Support
- WAV (Waveform Audio)
- MP3 (MPEG Audio Layer 3)
- M4A (MPEG-4 Audio)
- FLAC (Free Lossless Audio Codec)
- OGG (Ogg Vorbis)
- WebM (Web Audio)

### Output Formats
- Verbose JSON (detailed with segments)
- Standard JSON
- Plain Text
- SRT Subtitles
- VTT Subtitles

### Confidence Scoring
- **High (90-100%)**: Excellent quality, use as-is
- **Medium (70-89%)**: Good quality, spot-check recommended
- **Low (<70%)**: Manual review required

## 🛠️ Technology Stack

### Frontend
- **React 18.2** - UI framework
- **Tailwind CSS 3.3** - Styling
- **Vite 5.0** - Build tool
- **Axios** - HTTP client
- **Lucide React** - Icons
- **React Dropzone** - File upload

### Backend
- **Flask 3.0** - Web framework
- **Azure OpenAI SDK** - Whisper API
- **Python-dotenv** - Environment management
- **Flask-CORS** - Cross-origin support

## 🧪 Testing

```bash
# Install test dependencies
pip install pytest pytest-cov pytest-mock

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# View coverage report
open htmlcov/index.html
```

## 🔒 Security

- API keys stored in environment variables (not in code)
- CORS configured for specific origins
- File size and format validation
- Input sanitization on all endpoints
- Automatic temporary file cleanup
- No credentials in version control

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service) for Whisper API
- [React](https://react.dev/) for the frontend framework
- [Tailwind CSS](https://tailwindcss.com/) for styling
- [Flask](https://flask.palletsprojects.com/) for the backend API
- [OpenAI Whisper](https://openai.com/research/whisper) for the transcription model

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/Speech-To-Text/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/Speech-To-Text/discussions)
- **Documentation**: Check the `docs/` folder

## 🗺️ Roadmap

- [ ] Real-time audio transcription
- [ ] Multi-language UI support
- [ ] Speaker diarization
- [ ] Custom vocabulary support
- [ ] Transcript search and filtering
- [ ] Audio waveform visualization
- [ ] Docker containerization
- [ ] Cloud deployment templates

## 📊 Statistics

- **Frontend Components**: 4 main + services
- **Backend Endpoints**: 5 REST APIs
- **Supported Formats**: 6 audio formats
- **Output Formats**: 5 transcript formats
- **Test Coverage**: Comprehensive unit & integration tests
- **Documentation**: 2000+ lines

---

<div align="center">

**Built with ❤️ using React, Tailwind CSS, Flask, and Azure OpenAI**

⭐ Star this repo if you find it helpful!

[Report Bug](https://github.com/YOUR_USERNAME/Speech-To-Text/issues) • [Request Feature](https://github.com/YOUR_USERNAME/Speech-To-Text/issues)

</div>
