"""
Example usage of the Agricultural Disease Analysis System
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from agents.fusion_agent import FusionDecisionAgent
from utils.output_formatter import OutputFormatter


def example_single_analysis():
    """Example: Analyze a single plant image"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Single Image Analysis")
    print("="*60)
    
    agent = FusionDecisionAgent()
    
    # Example image path (you'll need to replace with actual path)
    image_path = "data/images/tomatoes/sample.jpg"
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"Note: Sample image not found at {image_path}")
        print("Please add your own plant images to analyze.")
        return
    
    # Analyze the image
    result = agent.analyze_plant(image_path, plant_type="tomato")
    
    # Display results
    print(OutputFormatter.format_as_text(result))


def example_batch_analysis():
    """Example: Analyze multiple images"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Batch Analysis")
    print("="*60)
    
    agent = FusionDecisionAgent()
    
    # Find all tomato images
    tomato_dir = Path("data/images/tomatoes")
    
    if not tomato_dir.exists() or not any(tomato_dir.iterdir()):
        print(f"Note: No images found in {tomato_dir}")
        print("Please add plant images to analyze.")
        return
    
    image_paths = [
        str(p) for p in tomato_dir.glob("*.jpg")
    ]
    
    if image_paths:
        batch_result = agent.batch_analyze(image_paths, plant_type="tomato")
        
        print(f"\nAnalyzed {len(image_paths)} images")
        print(f"Summary: {batch_result['summary']}")


def example_knowledge_base():
    """Example: Build and query knowledge base"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Knowledge Base Operations")
    print("="*60)
    
    agent = FusionDecisionAgent()
    
    # Check PDF directory
    pdf_dir = Path("data/pdfs")
    pdf_files = list(pdf_dir.glob("*.pdf")) if pdf_dir.exists() else []
    
    if pdf_files:
        print(f"Found {len(pdf_files)} PDF files")
        print("Rebuilding knowledge base...")
        
        result = agent.rebuild_knowledge_base()
        print(f"Indexed {result['statistics']['total_diseases']} diseases")
    else:
        print(f"Note: No PDF files found in {pdf_dir}")
        print("Add scientific PDFs to build the knowledge base.")
    
    # Query disease information
    print("\nQuerying 'Early Blight'...")
    info = agent.document_agent.query_disease("Early Blight")
    
    if info:
        print(f"✓ Found information: {info.get('name')}")
        if 'symptoms' in info:
            print(f"  Symptoms: {info['symptoms'][:100]}...")
    else:
        print("✗ No information found")


def example_system_status():
    """Example: Check system status"""
    print("\n" + "="*60)
    print("EXAMPLE 4: System Status")
    print("="*60)
    
    agent = FusionDecisionAgent()
    status = agent.get_system_status()
    
    print("\nVision Agent:")
    print(f"  Status: {status['vision_agent']['status']}")
    print(f"  Using OpenAI: {status['vision_agent']['using_openai']}")
    
    print("\nDocument Agent:")
    print(f"  Status: {status['document_agent']['status']}")
    print(f"  Diseases Indexed: {status['document_agent']['diseases_indexed']}")
    
    print("\nFusion Agent:")
    print(f"  Status: {status['fusion_agent']['status']}")
    print(f"  Confidence Threshold: {status['fusion_agent']['confidence_threshold']:.0%}")


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print(" Agricultural Disease Analysis System - Usage Examples")
    print("="*70)
    
    # Check configuration
    from config.settings import OPENAI_API_KEY
    
    if not OPENAI_API_KEY:
        print("\n⚠️  WARNING: OPENAI_API_KEY not configured")
        print("Please set your API key in .env file for full functionality\n")
    
    try:
        example_system_status()
        example_knowledge_base()
        example_single_analysis()
        example_batch_analysis()
        
        print("\n" + "="*70)
        print(" Examples Complete!")
        print("="*70)
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
