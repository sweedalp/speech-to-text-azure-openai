# 🎯 Complete Setup Instructions

## What You're Setting Up

A complete Speech-to-Text application with:
1. **Flask API Backend** - Handles audio processing and Azure OpenAI integration
2. **React Frontend** - Beautiful, responsive web interface
3. **CLI Tool** - Command-line option for automation

## 📋 Prerequisites Checklist

Before starting, ensure you have:
- [ ] Python 3.8 or higher
- [ ] Node.js 16 or higher
- [ ] Azure OpenAI API credentials
- [ ] Internet connection
- [ ] 500 MB free disk space

## 🚀 Installation Steps

### Step 1: Verify Python Installation

```powershell
python --version
```

Should show: `Python 3.8.x` or higher

If not installed:
1. Download from https://www.python.org/downloads/
2. Run installer
3. ✅ Check "Add Python to PATH"
4. Restart PowerShell

### Step 2: Verify Node.js Installation

```powershell
node --version
npm --version
```

Should show: `v16.x.x` or higher

If not installed:
1. Download from https://nodejs.org/
2. Run installer (choose LTS version)
3. Restart PowerShell

### Step 3: Clone or Download Project

If you already have the project folder, skip this.

Otherwise:
```powershell
cd c:\Users\HP\Downloads\python_projects
# Project should be in Speech_To_Text folder
```

### Step 4: Setup Backend

```powershell
# Navigate to project
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install Python dependencies
pip install -r requirements_api.txt
```

**Expected output:**
```
Successfully installed flask-3.0.0 flask-cors-4.0.0 openai-1.12.0 ...
```

### Step 5: Verify Configuration

```powershell
# Check .env file exists
Get-Content .env
```

**Should show your Azure credentials:**
```
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_DEPLOYMENT_NAME=whisper
```

Replace these with your actual Azure OpenAI credentials from the Azure Portal.

### Step 6: Setup Frontend

```powershell
# Navigate to frontend folder
cd frontend

# Install Node.js dependencies (takes 2-3 minutes)
npm install
```

**Expected output:**
```
added 1234 packages in 2m
```

### Step 7: Test Backend

```powershell
# Make sure you're in project root
cd ..

# Activate venv if not already
.\venv\Scripts\Activate.ps1

# Start Flask server
python app.py
```

**Expected output:**
```
============================================================
Speech-to-Text API Server Starting
============================================================
 * Running on http://127.0.0.1:5000
```

✅ If you see this, backend is working!

**Keep this terminal open!**

### Step 8: Test Frontend

Open a **NEW** PowerShell window:

```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text\frontend
npm run dev
```

**Expected output:**
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

✅ If you see this, frontend is working!

### Step 9: Open Browser

Navigate to: **http://localhost:3000**

You should see:
- Large "Speech-to-Text Utility" header with gradient text
- Four feature cards
- Drag & drop upload area
- Beautiful gradient background

## ✅ Verification Checklist

Check all of these:

- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Browser shows the app at localhost:3000
- [ ] No error messages in either terminal
- [ ] Upload area is visible and responsive
- [ ] Can click "Advanced Settings" to expand

## 🎉 You're Ready!

Try uploading a test audio file to verify everything works.

## 🔧 Quick Commands Reference

### Start Backend
```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text
.\venv\Scripts\Activate.ps1
python app.py
```

### Start Frontend
```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text\frontend
npm run dev
```

### Stop Servers
Press `Ctrl + C` in each terminal

### Automated Start (Advanced)
```powershell
cd c:\Users\HP\Downloads\python_projects\Speech_To_Text
.\start_dev.ps1
```

## 🐛 Troubleshooting Setup

### "venv\Scripts\Activate.ps1 cannot be loaded"
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then try activating venv again.

### "python: command not found"
**Solution:**
- Python not installed or not in PATH
- Reinstall Python with "Add to PATH" checked
- Restart PowerShell

### "node: command not found"
**Solution:**
- Node.js not installed
- Install from nodejs.org
- Restart PowerShell

### "npm install" fails
**Solution:**
```powershell
npm cache clean --force
npm install
```

### Port 5000 already in use
**Solution:**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill it
taskkill /PID <PID_FROM_ABOVE> /F

# Or edit app.py line: app.run(port=5001)
```

### Port 3000 already in use
**Solution:**
```powershell
# Start on different port
npm run dev -- --port 3001
```

### Backend starts but frontend can't connect
**Solution:**
1. Check backend is running: http://localhost:5000/api/health
2. Check CORS is enabled in app.py
3. Clear browser cache
4. Restart both servers

### "Module not found" errors
**Solution:**
```powershell
# Backend
pip install -r requirements_api.txt --force-reinstall

# Frontend
cd frontend
rm -rf node_modules
npm install
```

## 📁 File Structure Verification

After setup, you should have:

```
Speech_To_Text/
├── venv/                  ✅ Virtual environment
├── app.py                 ✅ Flask server
├── .env                   ✅ Credentials
├── requirements_api.txt   ✅ Python deps
├── logs/                  ✅ Created on first run
├── uploads/               ✅ Created on first run
└── frontend/
    ├── node_modules/      ✅ After npm install
    ├── src/               ✅ React components
    ├── package.json       ✅ Dependencies list
    └── build/             ⏸️  Created on npm run build
```

## 🎓 Next Steps

Now that setup is complete:

1. **Read**: [QUICKSTART.md](QUICKSTART.md) - How to use the web app
2. **Read**: [FRONTEND_README.md](FRONTEND_README.md) - Full documentation
3. **Try**: Upload a test audio file
4. **Explore**: Advanced settings and features
5. **Learn**: Check the example workflows

## 💡 Tips

- **Keep terminals organized**: Label them "Backend" and "Frontend"
- **Use bookmarks**: Save localhost:3000 for quick access
- **Check logs**: Both terminals show helpful debug info
- **Test small files first**: Verify everything works
- **Review results**: Check confidence scores

## 📞 Getting Help

If you encounter issues:

1. **Check error messages** in both terminals
2. **Review logs** in `logs/` folder
3. **Browser console** (F12) shows frontend errors
4. **Verify configuration** in .env file
5. **Check documentation** files

## 🎊 Success!

If you made it here and everything is running, congratulations! 🎉

You now have a fully functional Speech-to-Text application with:
- ✅ Modern web interface
- ✅ Powerful backend API
- ✅ Automatic retry logic
- ✅ Confidence scoring
- ✅ Multiple audio formats
- ✅ Responsive design
- ✅ Real-time progress
- ✅ Beautiful UI

**Happy transcribing!** 🎤→📝
