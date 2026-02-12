# Multimodal Agricultural Disease Analysis System

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key_here
USE_OPENAI_VISION=true
```

## Usage

### Basic Analysis

```python
from main import analyze_plant_disease

# Analyze a single image
result = analyze_plant_disease("data/images/tomatoes/sample.jpg")
print(result)
```

### Command Line

```bash
python main.py --image "path/to/image.jpg"
```

### Batch Processing

```bash
python main.py --batch --directory "data/images/tomatoes"
```

## Data Setup

### Images
Place your plant images in:
- `data/images/tomatoes/`
- `data/images/oranges/`
- `data/images/lemons/`

### Scientific PDFs
Place PDF documents in:
- `data/pdfs/`

The system will automatically process PDFs and build the knowledge base.

## System Architecture

The system uses three communicating agents:

1. **Vision Detection Agent** - Analyzes plant images
2. **Document Intelligence Agent** - Extracts knowledge from PDFs
3. **Fusion Decision Agent** - Combines both sources

## Output Format

```json
{
  "plant_type": "tomato",
  "detected_disease": "Early Blight",
  "confidence_score": 0.85,
  "flag_for_review": false,
  "visual_symptoms": ["dark spots", "yellowing"],
  "scientific_knowledge": {
    "available": true,
    "symptoms": "...",
    "causes": "...",
    "treatment": "...",
    "prevention": "..."
  },
  "recommended_actions": ["..."]
}
```

## Requirements

- Python 3.8+
- OpenAI API key (for vision analysis)
- PDF documents for knowledge base (optional)
