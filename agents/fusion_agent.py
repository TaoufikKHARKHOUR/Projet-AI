"""
Fusion Decision Agent - Combines vision and document knowledge
"""
from typing import Dict, Optional
import logging

from agents.vision_agent import VisionDetectionAgent
from agents.document_agent import DocumentIntelligenceAgent
from utils.output_formatter import OutputFormatter
from config.settings import CONFIDENCE_THRESHOLD

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FusionDecisionAgent:
    """
    Agent responsible for combining vision detection results with
    document knowledge to produce comprehensive disease reports.
    
    This agent implements the communication protocol between agents.
    """
    
    def __init__(self):
        self.vision_agent = VisionDetectionAgent()
        self.document_agent = DocumentIntelligenceAgent()
        logger.info("Fusion Agent initialized with Vision and Document agents")
    
    def analyze_plant(
        self, 
        image_path: str, 
        plant_type: Optional[str] = None
    ) -> Dict:
        """
        Complete analysis pipeline: vision detection + document fusion
        
        Communication Protocol:
        1. Vision Agent analyzes the image
        2. Fusion Agent queries Document Agent for disease knowledge
        3. If knowledge exists: merge and enrich
        4. If not: use vision-only with clear messaging
        5. Generate final structured report
        
        Args:
            image_path: Path to plant image
            plant_type: Optional plant type hint
            
        Returns:
            Complete analysis result with recommendations
        """
        logger.info(f"Starting analysis for: {image_path}")
        
        # Step 1: Vision Analysis
        logger.info("Step 1: Vision Detection Agent analyzing image...")
        vision_result = self.vision_agent.analyze_image(image_path, plant_type)
        
        detected_disease = vision_result.get('detected_disease', 'Unknown')
        confidence = vision_result.get('confidence_score', 0.0)
        plant = vision_result.get('plant_type', plant_type or 'unknown')
        
        logger.info(f"Vision detected: {detected_disease} (confidence: {confidence:.2%})")
        
        # Step 2: Query Document Agent
        logger.info(f"Step 2: Querying Document Agent about '{detected_disease}'...")
        scientific_knowledge = None
        
        if detected_disease and detected_disease.lower() not in ['unknown', 'error', 'healthy']:
            has_knowledge = self.document_agent.has_knowledge(detected_disease)
            
            if has_knowledge:
                logger.info(f"✓ Document knowledge found for '{detected_disease}'")
                scientific_knowledge = self.document_agent.query_disease(detected_disease)
            else:
                logger.info(f"✗ No document knowledge available for '{detected_disease}'")
                scientific_knowledge = {
                    "available": False,
                    "message": "No supporting document knowledge available."
                }
        else:
            scientific_knowledge = {
                "available": False,
                "message": "No document query needed for this detection."
            }
        
        # Step 3: Conditional Knowledge Use & Fusion
        logger.info("Step 3: Fusing vision and document knowledge...")
        
        # Step 4: Final Report Generation
        logger.info("Step 4: Generating final report...")
        final_result = OutputFormatter.format_detection_result(
            plant_type=plant,
            detected_disease=detected_disease,
            confidence_score=confidence,
            visual_symptoms=vision_result.get('visual_symptoms', []),
            scientific_knowledge=scientific_knowledge,
            image_path=image_path
        )
        
        # Add fusion metadata
        final_result['fusion_metadata'] = {
            "vision_analysis_performed": True,
            "document_knowledge_queried": detected_disease not in ['unknown', 'error'],
            "knowledge_available": scientific_knowledge.get('available', False) if scientific_knowledge else False,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "flagged_for_review": confidence < CONFIDENCE_THRESHOLD
        }
        
        # Log final decision
        if final_result['flag_for_review']:
            logger.warning(f"⚠️ Analysis flagged for human review (confidence: {confidence:.2%} < {CONFIDENCE_THRESHOLD:.2%})")
        else:
            logger.info(f"✓ Analysis complete (confidence: {confidence:.2%})")
        
        return final_result
    
    def batch_analyze(
        self, 
        image_paths: list, 
        plant_type: Optional[str] = None
    ) -> Dict:
        """
        Analyze multiple plant images and provide batch summary
        
        Args:
            image_paths: List of image paths
            plant_type: Optional plant type hint for all images
            
        Returns:
            Dictionary with individual results and batch summary
        """
        logger.info(f"Starting batch analysis of {len(image_paths)} images")
        
        results = []
        for i, image_path in enumerate(image_paths, 1):
            logger.info(f"\n{'='*60}")
            logger.info(f"Processing image {i}/{len(image_paths)}")
            logger.info(f"{'='*60}")
            
            result = self.analyze_plant(image_path, plant_type)
            results.append(result)
        
        # Generate batch summary
        summary = OutputFormatter.batch_summary(results)
        
        logger.info(f"\n{'='*60}")
        logger.info(f"Batch analysis complete: {summary['total_analyzed']} images processed")
        logger.info(f"Flagged for review: {summary['flagged_for_review']}")
        logger.info(f"Average confidence: {summary['average_confidence']:.2%}")
        logger.info(f"{'='*60}")
        
        return {
            "results": results,
            "summary": summary
        }
    
    def rebuild_knowledge_base(self, pdf_directory: Optional[str] = None) -> Dict:
        """
        Rebuild the document knowledge base from PDFs
        
        Args:
            pdf_directory: Directory containing PDF files
            
        Returns:
            Processing statistics
        """
        logger.info("Rebuilding knowledge base from PDFs...")
        
        results = self.document_agent.process_pdf_directory(pdf_directory)
        stats = self.document_agent.get_statistics()
        
        logger.info(f"Knowledge base rebuilt: {stats['total_diseases']} diseases indexed")
        
        return {
            "pdfs_processed": len(results),
            "statistics": stats
        }
    
    def get_system_status(self) -> Dict:
        """Get status of all agents and knowledge base"""
        
        kb_stats = self.document_agent.get_statistics()
        vision_available = self.vision_agent.use_openai
        
        return {
            "vision_agent": {
                "status": "operational" if vision_available else "limited",
                "using_openai": vision_available
            },
            "document_agent": {
                "status": "operational",
                "diseases_indexed": kb_stats['total_diseases'],
                "sources": kb_stats['total_sources']
            },
            "fusion_agent": {
                "status": "operational",
                "confidence_threshold": CONFIDENCE_THRESHOLD
            }
        }


if __name__ == "__main__":
    # Test the fusion agent
    import sys
    import json
    
    agent = FusionDecisionAgent()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "analyze":
            # Analyze single image
            if len(sys.argv) > 2:
                image_path = sys.argv[2]
                plant_type = sys.argv[3] if len(sys.argv) > 3 else None
                
                result = agent.analyze_plant(image_path, plant_type)
                
                # Print formatted output
                print(OutputFormatter.format_as_text(result))
                
                # Optionally save as JSON
                if len(sys.argv) > 4 and sys.argv[4] == "--save":
                    output_path = f"analysis_result_{Path(image_path).stem}.json"
                    OutputFormatter.save_result(result, output_path, format="json")
                    print(f"\nResult saved to: {output_path}")
        
        elif command == "rebuild":
            # Rebuild knowledge base
            result = agent.rebuild_knowledge_base()
            print(json.dumps(result, indent=2))
        
        elif command == "status":
            # Show system status
            status = agent.get_system_status()
            print(json.dumps(status, indent=2))
    
    else:
        print("Usage:")
        print("  python fusion_agent.py analyze <image_path> [plant_type] [--save]")
        print("  python fusion_agent.py rebuild")
        print("  python fusion_agent.py status")
