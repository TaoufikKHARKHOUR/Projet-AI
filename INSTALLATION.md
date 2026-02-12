# Installation Complete Guide - Python Setup Required

## ⚠️ Python Not Found

Python is not currently installed on your system. You need to install it first before using this application.

---

## 📥 Step 1: Download Python

### Option A: Official Python Website (Recommended)

1. **Download Python 3.12** (latest stable version)
   - Visit: https://www.python.org/downloads/
   - Click the yellow "Download Python 3.12.x" button
   - This will download the installer

2. **Run the Installer**
   - ✅ **IMPORTANT**: Check "Add Python to PATH" at the bottom
   - Click "Install Now"
   - Wait for installation to complete

### Option B: Microsoft Store (Easier but sometimes limited)

1. Open Microsoft Store
2. Search for "Python 3.12"
3. Click "Get" or "Install"

---

## ✅ Step 2: Verify Python Installation

After installing, **restart your terminal** and run:

```bash
python --version
```

**Expected output:** `Python 3.12.x` (or similar)

If this doesn't work, try:
```bash
python3 --version
```

---

## 📦 Step 3: Install Project Dependencies

Once Python is installed:

```bash
cd "c:\Users\Tawfik\Desktop\Projet AI"
pip install -r requirements.txt
```

This will install:
- `openai` - For vision analysis
- `pdfplumber` - For PDF processing
- `Pillow` - For image handling
- `python-dotenv` - For environment variables
- `langchain` - For AI orchestration

---

## 🔑 Step 4: Configure OpenAI API (Optional)

### If you have an OpenAI API key:

1. Create a file named `.env` in the project directory
2. Add your API key:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
USE_OPENAI_VISION=true
```

### If you don't have an API key:

The system will work in **limited mode**:
- ✅ Document intelligence fully functional
- ✅ Knowledge base building works
- ⚠️ Vision analysis will use fallback mode

To get an API key: https://platform.openai.com/api-keys

---

## 🚀 Step 5: Run the System

Once Python and dependencies are installed:

### Check system status:
```bash
python main.py --status
```

### Run example usage:
```bash
python example_usage.py
```

### Analyze an image (once you have images):
```bash
python main.py --image "data/images/tomatoes/your_image.jpg" --plant tomato
```

---

## 🎯 Quick Command Reference

After Python is installed, run these commands in order:

```bash
# Navigate to project
cd "c:\Users\Tawfik\Desktop\Projet AI"

# Install dependencies
pip install -r requirements.txt

# Check system status
python main.py --status

# Run examples
python example_usage.py

# Run tests
python tests/test_system.py
```

---

## 🆘 Troubleshooting

### "pip is not recognized"

Try:
```bash
python -m pip install -r requirements.txt
```

### "Permission denied" when installing

Run PowerShell as Administrator, or:
```bash
pip install --user -r requirements.txt
```

### Still can't find Python

1. Search Windows for "Environment Variables"
2. Edit "Path" variable
3. Add Python installation directory (usually `C:\Users\YourName\AppData\Local\Programs\Python\Python312`)
4. Restart terminal

---

## 📋 Installation Checklist

- [ ] Python 3.8+ downloaded and installed
- [ ] "Add to PATH" was checked during installation
- [ ] Terminal restarted
- [ ] `python --version` works
- [ ] Dependencies installed with `pip install -r requirements.txt`
- [ ] (Optional) `.env` file created with API key
- [ ] `python main.py --status` runs successfully

---

## 🎉 Once Installed

After completing installation, you can:

1. **Add plant images** to `data/images/[tomatoes|oranges|lemons]/`
2. **Add scientific PDFs** to `data/pdfs/`
3. **Build knowledge base**: `python main.py --rebuild`
4. **Analyze images**: `python main.py --image "path/to/image.jpg"`
5. **Batch process**: `python main.py --batch --directory "data/images/tomatoes"`

See [QUICKSTART.md](file:///c:/Users/Tawfik/Desktop/Projet%20AI/QUICKSTART.md) for more examples!
