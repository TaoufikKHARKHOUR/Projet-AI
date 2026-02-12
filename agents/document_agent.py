"""
Document Intelligence Agent - Extracts and queries disease knowledge from PDFs
"""
import json
from pathlib import Path
from typing import Dict, List, Optional
import logging

from utils.pdf_processor import PDFProcessor, batch_process_pdfs
from config.settings import DISEASE_DB_PATH, PDFS_DIR

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentIntelligenceAgent:
    """
    Agent responsible for extracting disease knowledge from scientific PDFs
    and providing queryable information.
    """
    
    def __init__(self, knowledge_base_path: str = None):
        self.kb_path = Path(knowledge_base_path or DISEASE_DB_PATH)
        self.knowledge_base = self._load_knowledge_base()
        logger.info(f"Document Agent initialized with {len(self.knowledge_base.get('diseases', {}))} diseases")
    
    def _load_knowledge_base(self) -> Dict:
        """Load the existing knowledge base from JSON"""
        if self.kb_path.exists():
            try:
                with open(self.kb_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading knowledge base: {e}")
                return {"diseases": {}}
        else:
            logger.warning("Knowledge base not found, creating new one")
            return {"diseases": {}}
    
    def _save_knowledge_base(self):
        """Save the knowledge base to JSON"""
        try:
            self.kb_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.kb_path, 'w', encoding='utf-8') as f:
                json.dump(self.knowledge_base, indent=2, fp=f, ensure_ascii=False)
            logger.info(f"Knowledge base saved with {len(self.knowledge_base['diseases'])} diseases")
        except Exception as e:
            logger.error(f"Error saving knowledge base: {e}")
    
    def process_pdf(self, pdf_path: str) -> Dict:
        """
        Process a single PDF and extract disease information
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Processing result with extracted diseases
        """
        processor = PDFProcessor(pdf_path)
        result = processor.process_document()
        
        if result.get('diseases'):
            # Add diseases to knowledge base
            for disease_info in result['diseases']:
                disease_name = disease_info.get('name', 'Unknown Disease')
                self._add_disease_to_kb(disease_name, disease_info, result['source_file'])
            
            self._save_knowledge_base()
            logger.info(f"Processed {pdf_path}: added {len(result['diseases'])} diseases")
        
        return result
    
    def process_pdf_directory(self, pdf_directory: str = None) -> List[Dict]:
        """
        Process all PDFs in a directory and build the knowledge base
        
        Args:
            pdf_directory: Directory containing PDF files (defaults to PDFS_DIR)
            
        Returns:
            List of processing results
        """
        pdf_dir = pdf_directory or PDFS_DIR
        results = batch_process_pdfs(pdf_dir)
        
        total_diseases = 0
        for result in results:
            if result.get('diseases'):
                for disease_info in result['diseases']:
                    disease_name = disease_info.get('name', 'Unknown Disease')
                    self._add_disease_to_kb(disease_name, disease_info, result['source_file'])
                    total_diseases += 1
        
        if total_diseases > 0:
            self._save_knowledge_base()
            logger.info(f"Processed {len(results)} PDFs, extracted {total_diseases} disease entries")
        
        return results
    
    def _add_disease_to_kb(self, disease_name: str, disease_info: Dict, source_file: str):
        """Add or update a disease in the knowledge base"""
        
        # Normalize disease name
        disease_key = disease_name.lower().strip()
        
        # Create or update disease entry
        if disease_key not in self.knowledge_base['diseases']:
            self.knowledge_base['diseases'][disease_key] = {
                "name": disease_name,
                "sources": [source_file]
            }
        else:
            # Update existing entry if source is new
            if source_file not in self.knowledge_base['diseases'][disease_key]['sources']:
                self.knowledge_base['diseases'][disease_key]['sources'].append(source_file)
        
        # Add available information fields
        for field in ['symptoms', 'causes', 'risk_factors', 'treatment', 'prevention']:
            if field in disease_info and disease_info[field]:
                self.knowledge_base['diseases'][disease_key][field] = disease_info[field]
    
    def query_disease(self, disease_name: str) -> Optional[Dict]:
        """
        Query the knowledge base for information about a specific disease
        
        Args:
            disease_name: Name of the disease to query
            
        Returns:
            Disease information dict or None if not found
        """
        disease_key = disease_name.lower().strip()
        
        # Direct match
        if disease_key in self.knowledge_base['diseases']:
            disease_info = self.knowledge_base['diseases'][disease_key].copy()
            disease_info['available'] = True
            return disease_info
        
        # Partial match
        for key, info in self.knowledge_base['diseases'].items():
            if disease_key in key or key in disease_key:
                disease_info = info.copy()
                disease_info['available'] = True
                logger.info(f"Partial match: '{disease_name}' matched with '{info['name']}'")
                return disease_info
        
        # No match found
        logger.info(f"No knowledge found for disease: {disease_name}")
        return None
    
    def has_knowledge(self, disease_name: str) -> bool:
        """
        Check if the knowledge base has information about a disease
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            True if knowledge exists, False otherwise
        """
        return self.query_disease(disease_name) is not None
    
    def get_all_diseases(self) -> List[str]:
        """Get list of all diseases in the knowledge base"""
        return [info['name'] for info in self.knowledge_base['diseases'].values()]
    
    def get_statistics(self) -> Dict:
        """Get statistics about the knowledge base"""
        diseases = self.knowledge_base.get('diseases', {})
        
        stats = {
            "total_diseases": len(diseases),
            "diseases_with_symptoms": sum(1 for d in diseases.values() if 'symptoms' in d),
            "diseases_with_treatment": sum(1 for d in diseases.values() if 'treatment' in d),
            "diseases_with_prevention": sum(1 for d in diseases.values() if 'prevention' in d),
            "total_sources": len(set(
                source for d in diseases.values() 
                for source in d.get('sources', [])
            ))
        }
        
        return stats


if __name__ == "__main__":
    # Test the document agent
    import sys
    
    agent = DocumentIntelligenceAgent()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "process":
            # Process PDFs
            if len(sys.argv) > 2:
                # Process specific PDF
                pdf_path = sys.argv[2]
                result = agent.process_pdf(pdf_path)
                print(f"Processed: {result['source_file']}")
                print(f"Found {len(result.get('diseases', []))} disease sections")
            else:
                # Process all PDFs in directory
                results = agent.process_pdf_directory()
                print(f"Processed {len(results)} PDF files")
        
        elif command == "query":
            # Query disease
            if len(sys.argv) > 2:
                disease_name = sys.argv[2]
                info = agent.query_disease(disease_name)
                if info:
                    print(f"\n=== {info['name']} ===")
                    for key, value in info.items():
                        if key not in ['name', 'sources', 'available']:
                            print(f"{key.title()}: {value}")
                else:
                    print(f"No information found for: {disease_name}")
        
        elif command == "stats":
            # Show statistics
            stats = agent.get_statistics()
            print("\n=== Knowledge Base Statistics ===")
            for key, value in stats.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
    
    else:
        print("Usage:")
        print("  python document_agent.py process [pdf_path]")
        print("  python document_agent.py query <disease_name>")
        print("  python document_agent.py stats")
