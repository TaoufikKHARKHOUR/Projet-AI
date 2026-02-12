"""
Configuration settings for the Agricultural Disease Analysis System
"""
import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
IMAGES_DIR = DATA_DIR / "images"
PDFS_DIR = DATA_DIR / "pdfs"
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
DISEASE_DB_PATH = KNOWLEDGE_BASE_DIR / "disease_db.json"

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
USE_OPENAI_VISION = os.getenv("USE_OPENAI_VISION", "true").lower() == "true"

# Vision Model Settings
VISION_MODEL = "gpt-4o"  # OpenAI's vision model
MAX_IMAGE_SIZE = (1024, 1024)  # Max image dimensions for processing

# Detection Settings
CONFIDENCE_THRESHOLD = 0.70  # Below this, flag for human review
SUPPORTED_PLANTS = ["tomato", "orange", "lemon"]

# Common disease categories for each plant type
COMMON_DISEASES = {
    "tomato": [
        "Early Blight",
        "Late Blight",
        "Septoria Leaf Spot",
        "Bacterial Spot",
        "Mosaic Virus",
        "Leaf Mold",
        "Target Spot",
        "Yellow Leaf Curl Virus",
        "Healthy"
    ],
    "orange": [
        "Citrus Canker",
        "Citrus Greening (HLB)",
        "Melanose",
        "Black Spot",
        "Anthracnose",
        "Healthy"
    ],
    "lemon": [
        "Citrus Canker",
        "Citrus Greening (HLB)",
        "Melanose",
        "Black Spot",
        "Anthracnose",
        "Sooty Mold",
        "Healthy"
    ]
}

# Document Processing Settings
PDF_EXTRACTION_METHOD = "pdfplumber"  # or "pypdf2"
MAX_PDF_PAGES = 100  # Maximum pages to process per PDF

# Output Settings
OUTPUT_FORMAT = "json"  # or "text"
INCLUDE_VISUAL_SYMPTOMS = True
INCLUDE_RECOMMENDATIONS = True

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = BASE_DIR / "agricultural_analysis.log"
