"""
PDF Processing Utilities for Agricultural Disease Knowledge Extraction
"""
import pdfplumber
import re
from pathlib import Path
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PDFProcessor:
    """Extract and structure text from scientific PDF documents"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)
        self.text = ""
        self.pages = []
        
    def extract_text(self) -> str:
        """Extract all text from the PDF"""
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        self.pages.append(page_text)
                        self.text += page_text + "\n\n"
            
            logger.info(f"Successfully extracted text from {self.pdf_path.name}")
            return self.text
        
        except Exception as e:
            logger.error(f"Error extracting text from {self.pdf_path}: {e}")
            return ""
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove page numbers
        text = re.sub(r'\bPage \d+\b', '', text, flags=re.IGNORECASE)
        # Normalize line breaks
        text = text.replace('\n\n', '\n').strip()
        return text
    
    def extract_disease_sections(self, text: str) -> List[Dict[str, str]]:
        """
        Extract disease information sections from text.
        Looks for common patterns in scientific documents.
        """
        diseases = []
        
        # Common section headers
        section_patterns = {
            'name': r'(?:Disease Name|Disease|Pathogen):\s*([^\n]+)',
            'symptoms': r'(?:Symptoms|Clinical Signs|Manifestation):\s*([^\n]+(?:\n(?!\w+:)[^\n]+)*)',
            'causes': r'(?:Cause|Etiology|Pathogen|Agent):\s*([^\n]+(?:\n(?!\w+:)[^\n]+)*)',
            'risk_factors': r'(?:Risk Factors|Predisposing Factors):\s*([^\n]+(?:\n(?!\w+:)[^\n]+)*)',
            'treatment': r'(?:Treatment|Management|Control|Therapy):\s*([^\n]+(?:\n(?!\w+:)[^\n]+)*)',
            'prevention': r'(?:Prevention|Prophylaxis|Control Measures):\s*([^\n]+(?:\n(?!\w+:)[^\n]+)*)',
        }
        
        # Split text into potential disease sections
        sections = re.split(r'\n(?=[A-Z][a-z]+\s+[A-Z][a-z]+)', text)
        
        for section in sections:
            disease_info = {}
            
            for key, pattern in section_patterns.items():
                match = re.search(pattern, section, re.IGNORECASE | re.MULTILINE)
                if match:
                    disease_info[key] = match.group(1).strip()
            
            if disease_info:
                diseases.append(disease_info)
        
        return diseases
    
    def process_document(self) -> Dict:
        """
        Complete processing pipeline: extract, clean, and structure
        """
        raw_text = self.extract_text()
        if not raw_text:
            return {"diseases": [], "error": "Failed to extract text"}
        
        cleaned_text = self.clean_text(raw_text)
        diseases = self.extract_disease_sections(cleaned_text)
        
        return {
            "source_file": self.pdf_path.name,
            "total_pages": len(self.pages),
            "diseases": diseases,
            "full_text": cleaned_text[:1000] + "..." if len(cleaned_text) > 1000 else cleaned_text
        }


def batch_process_pdfs(pdf_directory: str) -> List[Dict]:
    """Process all PDFs in a directory"""
    pdf_dir = Path(pdf_directory)
    results = []
    
    if not pdf_dir.exists():
        logger.warning(f"PDF directory does not exist: {pdf_directory}")
        return results
    
    pdf_files = list(pdf_dir.glob("*.pdf"))
    logger.info(f"Found {len(pdf_files)} PDF files to process")
    
    for pdf_file in pdf_files:
        processor = PDFProcessor(pdf_file)
        result = processor.process_document()
        results.append(result)
    
    return results


if __name__ == "__main__":
    # Test the PDF processor
    import sys
    from config.settings import PDFS_DIR
    
    if len(sys.argv) > 1:
        pdf_path = sys.argv[1]
        processor = PDFProcessor(pdf_path)
        result = processor.process_document()
        print(f"Processed: {result['source_file']}")
        print(f"Found {len(result['diseases'])} disease sections")
    else:
        results = batch_process_pdfs(PDFS_DIR)
        print(f"Processed {len(results)} PDF files")
