# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Install Dependencies

```bash
cd "c:\Users\Tawfik\Desktop\Projet AI"
pip install -r requirements.txt
```

### 2. Configure (Optional)

For full vision capabilities, create `.env` file:

```bash
OPENAI_API_KEY=sk-your-key-here
```

**Without API key:** System works in fallback mode (document intelligence still functional).

### 3. Run the System

#### Check System Status
```bash
python main.py --status
```

#### Analyze an Image
```bash
python main.py --image "path/to/plant_image.jpg" --plant tomato
```

#### Build Knowledge Base from PDFs
```bash
# Add PDFs to data/pdfs/ first
python main.py --rebuild
```

#### Batch Process Images
```bash
python main.py --batch --directory "data/images/tomatoes"
```

#### Run Examples
```bash
python example_usage.py
```

#### Run Tests
```bash
python tests/test_system.py
```

---

## 📂 Add Your Data

### Images
```
data/images/tomatoes/    ← Add tomato images here
data/images/oranges/     ← Add orange images here
data/images/lemons/      ← Add lemon images here
```

### Scientific PDFs
```
data/pdfs/               ← Add disease research PDFs here
```

---

## 🎯 What the System Does

1. **Vision Detection** - Analyzes plant images for diseases
2. **Document Intelligence** - Extracts knowledge from PDFs
3. **Knowledge Fusion** - Combines both sources
4. **Smart Recommendations** - Provides actionable advice

**Key Feature:** Low-confidence detections (< 70%) are automatically flagged for human review!

---

## 📖 Full Documentation

See [README.md](file:///c:/Users/Tawfik/Desktop/Projet%20AI/README.md) for complete documentation.
