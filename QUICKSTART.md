# Quick Start Guide - Speech-to-Text Web App

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies (One-time setup)

**Backend:**
```powershell
# Open PowerShell in project directory
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install Python packages
pip install -r requirements_api.txt
```

**Frontend:**
```powershell
# Navigate to frontend folder
cd frontend

# Install Node packages (may take 2-3 minutes)
npm install
```

### Step 2: Start the Application

**Option A - Manual Start (Recommended for first time):**

Open TWO PowerShell terminals:

**Terminal 1 - Backend:**
```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text
.\venv\Scripts\activate
python app.py
```
Wait for: `* Running on http://127.0.0.1:5000`

**Terminal 2 - Frontend:**
```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text\frontend
npm run dev
```
Wait for: `Local: http://localhost:3000/`

**Option B - One Command:**
```powershell
# From project root
.\start_dev.ps1
```

### Step 3: Open in Browser

Navigate to: **http://localhost:3000**

You should see the Speech-to-Text interface!

## 🎯 Using the App

1. **Upload**: Drag & drop an audio file (or click to browse)
2. **Settings**: (Optional) Expand "Advanced Settings" to add language or context
3. **Transcribe**: Click the big "Transcribe Audio" button
4. **Wait**: Watch the loading indicator (usually 10-30 seconds)
5. **Review**: Check your transcript, confidence score, and segments
6. **Export**: Copy to clipboard or download as .txt file

## 🎨 What You'll See

### Main Features:
- 🎯 **Drag & Drop Zone** - Beautiful upload area
- ⚙️ **Collapsible Settings** - Click to expand/collapse
- 📊 **Progress Bars** - Real-time upload/processing
- ✨ **Animated Indicators** - Smooth loading animations
- 🏷️ **Confidence Badges** - Color-coded quality scores
- 📝 **Editable Transcripts** - Click "Edit" to modify
- ⏱️ **Timestamped Segments** - Exact timestamps for each phrase

### Responsive Design:
- ✅ Desktop - Full featured layout
- ✅ Tablet - Optimized grid
- ✅ Mobile - Touch-friendly single column

## 🔧 Configuration Already Done!

Create a `.env` file with your Azure credentials:
```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_DEPLOYMENT_NAME=whisper
```

## ❓ Troubleshooting

### "Module not found" error
```powershell
pip install -r requirements_api.txt --force-reinstall
```

### "Cannot find module" in frontend
```powershell
cd frontend
rm -rf node_modules
npm install
```

### Port already in use
```powershell
# Find and kill process on port 5000 or 3000
netstat -ano | findstr :<PORT_NUMBER>
taskkill /PID <PID_NUMBER> /F
```

### API not connecting
1. Ensure backend is running (Terminal 1)
2. Check http://localhost:5000/api/health in browser
3. Verify no firewall blocking

## 📝 Example Workflow

**Medical Transcription:**
1. Upload recording
2. Set language: `en`
3. Add prompt: `Medical consultation recording`
4. Set confidence: `95%`
5. Transcribe & review

**Meeting Notes:**
1. Upload meeting.mp3
2. Format: `verbose_json`
3. Transcribe
4. Download transcript

**Video Subtitles:**
1. Upload video_audio.mp3
2. Format: `srt`
3. Download subtitles.srt

## 🎓 Tips for Best Results

✅ **Clear audio** = better transcripts
✅ **Know the language?** Specify it
✅ **Technical content?** Add context prompt
✅ **Critical work?** Raise confidence threshold
✅ **Multiple speakers?** Results may vary

## 📦 What's Included

### Components:
- **FileUpload** - Drag & drop with validation
- **LoadingIndicator** - Animated status display
- **TranscriptResult** - Rich results viewer
- **AdvancedSettings** - Configuration panel

### Features:
- ✨ Smooth animations
- 🎨 Gradient designs
- 📱 Mobile responsive
- ♿ Accessible
- 🌐 CORS enabled
- 🔄 Auto-retry logic
- 📊 Progress tracking
- 💾 Auto-cleanup

## 🚦 Status Indicators

### Colors:
- 🔵 **Blue** - Processing/Loading
- 🟢 **Green** - Success/High confidence
- 🟡 **Yellow** - Warning/Medium confidence
- 🔴 **Red** - Error/Low confidence

### Icons:
- ⏳ Spinning loader - Processing
- ✅ Check mark - Success
- ❌ X mark - Error
- ⚠️ Warning - Issues found

## 📚 Learn More

- **Full Documentation**: `FRONTEND_README.md`
- **CLI Tool**: `README.md`
- **API Reference**: Check Flask app endpoints
- **Tests**: Run `pytest` for backend tests

## 💡 Pro Tips

1. **Keep both terminals open** while using the app
2. **Check logs/** folder if issues occur
3. **Browser DevTools** (F12) shows detailed errors
4. **Test with small files** first
5. **Save important transcripts** immediately

---

**Ready to go!** 🎉 Open http://localhost:3000 and start transcribing!

**Questions?** Check the full documentation or review error messages in:
- Browser console (F12)
- Flask terminal output
- `logs/` directory
