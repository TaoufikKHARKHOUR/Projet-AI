"""
Main Entry Point for Agricultural Disease Analysis System
"""
import argparse
import sys
from pathlib import Path
import json
import logging

from agents.fusion_agent import FusionDecisionAgent
from utils.output_formatter import OutputFormatter
from config.settings import IMAGES_DIR, PDFS_DIR

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def analyze_single_image(image_path: str, plant_type: str = None, output_format: str = "text"):
    """Analyze a single plant image"""
    agent = FusionDecisionAgent()
    
    result = agent.analyze_plant(image_path, plant_type)
    
    if output_format == "json":
        print(OutputFormatter.format_as_json(result))
    else:
        print(OutputFormatter.format_as_text(result))
    
    return result


def analyze_batch(directory: str, plant_type: str = None, output_file: str = None):
    """Analyze all images in a directory"""
    agent = FusionDecisionAgent()
    
    # Find all images
    image_dir = Path(directory)
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp'}
    image_paths = [
        str(p) for p in image_dir.rglob('*') 
        if p.suffix.lower() in image_extensions
    ]
    
    if not image_paths:
        logger.warning(f"No images found in {directory}")
        return
    
    logger.info(f"Found {len(image_paths)} images to analyze")
    
    batch_result = agent.batch_analyze(image_paths, plant_type)
    
    # Print summary
    print("\n" + "="*60)
    print("BATCH ANALYSIS SUMMARY")
    print("="*60)
    print(f"Total Images: {batch_result['summary']['total_analyzed']}")
    print(f"Flagged for Review: {batch_result['summary']['flagged_for_review']}")
    print(f"Average Confidence: {batch_result['summary']['average_confidence']:.1%}")
    print("\nDisease Distribution:")
    for disease, count in batch_result['summary']['disease_distribution'].items():
        print(f"  {disease}: {count}")
    print("="*60)
    
    # Save results if requested
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(batch_result, f, indent=2, ensure_ascii=False)
        logger.info(f"Results saved to {output_file}")
    
    return batch_result


def rebuild_knowledge_base(pdf_directory: str = None):
    """Rebuild the disease knowledge base from PDFs"""
    agent = FusionDecisionAgent()
    
    result = agent.rebuild_knowledge_base(pdf_directory)
    
    print("\n" + "="*60)
    print("KNOWLEDGE BASE REBUILD COMPLETE")
    print("="*60)
    print(f"PDFs Processed: {result['pdfs_processed']}")
    print(f"Total Diseases: {result['statistics']['total_diseases']}")
    print(f"Diseases with Symptoms: {result['statistics']['diseases_with_symptoms']}")
    print(f"Diseases with Treatment: {result['statistics']['diseases_with_treatment']}")
    print(f"Diseases with Prevention: {result['statistics']['diseases_with_prevention']}")
    print("="*60)


def show_system_status():
    """Show status of all system components"""
    agent = FusionDecisionAgent()
    status = agent.get_system_status()
    
    print("\n" + "="*60)
    print("SYSTEM STATUS")
    print("="*60)
    print(json.dumps(status, indent=2))
    print("="*60)


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(
        description="Multimodal Agricultural Disease Analysis System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a single image
  python main.py --image data/images/tomatoes/sample.jpg --plant tomato
  
  # Batch analyze a directory
  python main.py --batch --directory data/images/tomatoes --output results.json
  
  # Rebuild knowledge base from PDFs
  python main.py --rebuild
  
  # Show system status
  python main.py --status
        """
    )
    
    parser.add_argument('--image', type=str, help='Path to single image to analyze')
    parser.add_argument('--plant', type=str, choices=['tomato', 'orange', 'lemon'], 
                       help='Plant type (optional hint)')
    parser.add_argument('--format', type=str, choices=['text', 'json'], default='text',
                       help='Output format (default: text)')
    
    parser.add_argument('--batch', action='store_true', help='Batch processing mode')
    parser.add_argument('--directory', type=str, help='Directory containing images')
    parser.add_argument('--output', type=str, help='Output file for batch results')
    
    parser.add_argument('--rebuild', action='store_true', 
                       help='Rebuild knowledge base from PDFs')
    parser.add_argument('--pdf-dir', type=str, help='PDF directory (default: data/pdfs)')
    
    parser.add_argument('--status', action='store_true', help='Show system status')
    
    args = parser.parse_args()
    
    try:
        if args.status:
            show_system_status()
        
        elif args.rebuild:
            rebuild_knowledge_base(args.pdf_dir)
        
        elif args.batch:
            if not args.directory:
                parser.error("--batch requires --directory")
            analyze_batch(args.directory, args.plant, args.output)
        
        elif args.image:
            analyze_single_image(args.image, args.plant, args.format)
        
        else:
            parser.print_help()
    
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
