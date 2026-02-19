# Speech-to-Text Web Application

A modern, responsive web application for converting speech to text using Azure OpenAI Whisper API.

## 🌟 Features

### Frontend (React + Tailwind CSS)
- 📤 **Drag & Drop File Upload** - Intuitive file selection
- 🎨 **Beautiful UI** - Modern, gradient-based design with Tailwind CSS
- 📱 **Fully Responsive** - Works seamlessly on desktop, tablet, and mobile
- ⚡ **Real-time Progress** - Upload and processing indicators
- 🔄 **Loading Animations** - Smooth cursor activity and status updates
- ✨ **Interactive Results** - Edit, copy, and download transcripts
- 🎯 **Confidence Scoring** - Visual quality indicators
- ⚙️ **Advanced Settings** - Language, prompts, and format options
- 📊 **Segment View** - Timestamped transcript segments

### Backend (Flask API)
- 🚀 **RESTful API** - Clean endpoint design
- 🔄 **Automatic Retry Logic** - Handles API failures gracefully
- ✅ **Validation** - File format and size checking
- 📝 **Detailed Logging** - Complete request/response tracking
- 🔐 **CORS Enabled** - Secure cross-origin requests
- 💾 **Temporary Storage** - Smart file cleanup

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
                   │
┌──────────────────▼──────────────────────────┐
│          Flask API (Port 5000)              │
│  ┌─────────────────────────────────────┐   │
│  │  Endpoints:                         │   │
│  │  - POST /api/transcribe             │   │
│  │  - POST /api/validate               │   │
│  │  - POST /api/correct                │   │
│  │  - GET  /api/config                 │   │
│  │  - GET  /api/health                 │   │
│  └─────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         Azure OpenAI Whisper API            │
└─────────────────────────────────────────────┘
```

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js 16+ and npm
- Azure OpenAI API credentials

### 1. Backend Setup

```bash
# Navigate to project root
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install Python dependencies
pip install -r requirements_api.txt

# Verify .env file has your credentials
# Should contain:
# AZURE_OPENAI_API_KEY=your_key
# AZURE_OPENAI_ENDPOINT=your_endpoint
# AZURE_DEPLOYMENT_NAME=your_deployment
```

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Create .env file for frontend (optional)
# If API runs on different host/port
echo "VITE_API_URL=http://localhost:5000/api" > .env
```

## 🚀 Running the Application

### Development Mode

#### Option 1: Run Both Servers Manually

**Terminal 1 - Backend (Flask):**
```bash
# From project root
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text
venv\Scripts\activate
python app.py
```
Server will start at: `http://localhost:5000`

**Terminal 2 - Frontend (React):**
```bash
# From project root
cd frontend
npm run dev
```
Server will start at: `http://localhost:3000`

#### Option 2: Use PowerShell Script

```powershell
# From project root
.\start_dev.ps1
```

### Production Build

```bash
# Build frontend
cd frontend
npm run build

# The built files will be in frontend/build/
# Flask will serve these automatically

# Run Flask in production mode
cd ..
venv\Scripts\activate
python app.py
```

Or use Gunicorn (production server):
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📱 Using the Application

### 1. **Upload Audio File**
   - Drag and drop an audio file onto the upload area
   - Or click to browse and select a file
   - Supported formats: WAV, MP3, M4A, FLAC, OGG, WebM
   - Maximum size: 25 MB

### 2. **Configure Settings (Optional)**
   - Click "Advanced Settings" to expand options
   - **Language Code**: Specify language (e.g., "en", "es") or leave blank for auto-detect
   - **Context Prompt**: Add context for better accuracy (e.g., "Medical consultation")
   - **Output Format**: Choose JSON, text, or subtitle formats
   - **Confidence Threshold**: Set minimum quality requirement (50-100%)

### 3. **Transcribe**
   - Click "Transcribe Audio" button
   - Watch real-time upload progress
   - Processing indicator shows transcription status
   - Results appear automatically when complete

### 4. **Review Results**
   - View file information (size, format, duration)
   - Check validation status and confidence scores
   - Read full transcript with formatting
   - Review timestamped segments (if available)

### 5. **Edit & Export**
   - Click "Edit" to modify transcript
   - Click "Copy to Clipboard" to copy text
   - Click "Download" to save as .txt file

### 6. **Transcribe Another**
   - Click "Transcribe Another File" to start over
   - Or "Clear" to remove current file

## 🎨 UI Features

### Responsive Design
- **Desktop (1024px+)**: Full layout with side-by-side elements
- **Tablet (768px-1023px)**: Adjusted grid layout
- **Mobile (<768px)**: Single column, optimized for touch

### Loading States
- **Upload Progress Bar**: Real-time upload percentage
- **Spinning Icon**: Processing indicator
- **Status Messages**: Clear feedback at each step
- **Color-coded States**: Blue (loading), green (success), red (error)

### Interactive Elements
- **Hover Effects**: Buttons and cards respond to mouse
- **Smooth Animations**: Slide-in effects for new content
- **Gradient Backgrounds**: Modern, eye-catching design
- **Custom Scrollbars**: Styled for better UX

### Confidence Badges
- 🟢 **High (90-100%)**: Green badge, excellent quality
- 🟡 **Medium (70-89%)**: Yellow badge, good quality
- 🔴 **Low (<70%)**: Red badge, needs review
- ⚪ **Unknown**: Blue badge, no confidence data

## 🔧 API Endpoints

### GET `/api/health`
Health check endpoint
```json
{
  "status": "healthy",
  "message": "API is running",
  "config_valid": true
}
```

### GET `/api/config`
Get configuration
```json
{
  "supported_formats": [".wav", ".mp3", ".m4a", ".flac", ".ogg", ".webm"],
  "max_file_size_mb": 25,
  "confidence_threshold": 0.7,
  "max_retries": 3
}
```

### POST `/api/transcribe`
Transcribe audio file

**Request (multipart/form-data):**
- `file`: Audio file (required)
- `language`: Language code (optional)
- `prompt`: Context prompt (optional)
- `format`: Response format (optional, default: verbose_json)
- `confidence_threshold`: Threshold (optional, default: 0.7)

**Response:**
```json
{
  "success": true,
  "text": "Transcribed text...",
  "language": "en",
  "duration": 45.2,
  "avg_confidence": 0.94,
  "attempts": 1,
  "segments": [...],
  "validation": {...},
  "file_info": {...}
}
```

### POST `/api/validate`
Validate transcript

**Request:**
```json
{
  "transcript": "Text to validate",
  "confidence": 0.85,
  "confidence_threshold": 0.7
}
```

### POST `/api/correct`
Apply corrections

**Request:**
```json
{
  "transcript": "Original text",
  "corrections": {
    "wrong_word": "correct_word"
  }
}
```

## 🛠️ Development

### Project Structure
```
Speech_To_Text/
├── app.py                          # Flask API server
├── config.py                       # Configuration
├── audio_handler.py                # Audio processing
├── speech_service.py               # Azure OpenAI integration
├── logger_util.py                  # Logging
├── requirements_api.txt            # Python dependencies
├── .env                            # Environment variables
├── uploads/                        # Temporary file storage
├── logs/                           # API logs
└── frontend/
    ├── package.json                # Node dependencies
    ├── vite.config.js              # Vite configuration
    ├── tailwind.config.js          # Tailwind CSS config
    ├── index.html                  # HTML template
    ├── src/
    │   ├── main.jsx                # React entry point
    │   ├── App.jsx                 # Main component
    │   ├── index.css               # Global styles
    │   ├── components/
    │   │   ├── FileUpload.jsx      # File upload component
    │   │   ├── LoadingIndicator.jsx # Loading states
    │   │   ├── TranscriptResult.jsx # Results display
    │   │   └── AdvancedSettings.jsx # Settings panel
    │   └── services/
    │       └── api.js              # API client
    └── build/                      # Production build
```

### Adding New Features

#### Frontend Component
```jsx
// frontend/src/components/NewComponent.jsx
import React from 'react';

const NewComponent = ({ prop1, prop2 }) => {
  return (
    <div className="card">
      {/* Component content */}
    </div>
  );
};

export default NewComponent;
```

#### Backend Endpoint
```python
# app.py
@app.route('/api/new-endpoint', methods=['POST'])
def new_endpoint():
    try:
        data = request.get_json()
        # Process data
        return jsonify({'success': True, 'result': result}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
```

## 🐛 Troubleshooting

### Frontend Issues

**Problem**: `npm install` fails
```bash
# Clear npm cache
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

**Problem**: Vite not starting
```bash
# Check if port 3000 is in use
netstat -ano | findstr :3000
# Kill the process or use different port
npm run dev -- --port 3001
```

**Problem**: API calls failing
- Check that Flask server is running on port 5000
- Verify CORS is enabled in Flask
- Check browser console for detailed errors

### Backend Issues

**Problem**: Import errors
```bash
# Reinstall dependencies
pip install -r requirements_api.txt --force-reinstall
```

**Problem**: Configuration errors
- Verify `.env` file exists in project root
- Check that all required variables are set
- Run `python config.py` to test configuration

**Problem**: Azure API errors
- Verify API key is correct and not expired
- Check endpoint URL format
- Confirm deployment name matches your Azure setup
- Review logs in `logs/` directory

### Common Errors

**File too large**
- Maximum file size is 25 MB
- Compress audio file or split into smaller chunks

**Unsupported format**
- Convert audio to supported format (WAV, MP3, etc.)
- Use FFmpeg or online converters

**Low confidence**
- Improve audio quality
- Add context prompt
- Specify language code
- Reduce background noise

## 📊 Performance Tips

### Frontend
- Images and assets are optimized automatically by Vite
- Lazy load components for large applications
- Use React.memo for expensive components
- Debounce user input for settings

### Backend
- File uploads are cleaned up automatically
- Consider adding caching for frequent requests
- Use Gunicorn with multiple workers for production
- Monitor API usage and quotas

## 🔒 Security

- API keys stored in `.env` (not in git)
- CORS configured for specific origins in production
- File size limits enforced
- Temporary files cleaned up after processing
- Input validation on all endpoints

## 📄 License

This project is provided as-is for educational and commercial use.

## 🙏 Acknowledgments

- Azure OpenAI for Whisper API
- React for frontend framework
- Tailwind CSS for styling
- Flask for backend API
- Vite for build tooling

---

**Need Help?** Check the logs or open an issue with detailed error information.
