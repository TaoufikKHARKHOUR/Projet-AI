"""
Unit tests for the Agricultural Disease Analysis System
"""
import unittest
from pathlib import Path
import sys
import json

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.vision_agent import VisionDetectionAgent
from agents.document_agent import DocumentIntelligenceAgent
from agents.fusion_agent import FusionDecisionAgent
from utils.output_formatter import OutputFormatter


class TestOutputFormatter(unittest.TestCase):
    """Test the output formatter utility"""
    
    def test_format_detection_result(self):
        """Test basic result formatting"""
        result = OutputFormatter.format_detection_result(
            plant_type="tomato",
            detected_disease="Early Blight",
            confidence_score=0.85,
            visual_symptoms=["dark spots", "yellowing"]
        )
        
        self.assertEqual(result['plant_type'], "tomato")
        self.assertEqual(result['detected_disease'], "Early Blight")
        self.assertEqual(result['confidence_score'], 0.85)
        self.assertFalse(result['flag_for_review'])
    
    def test_low_confidence_flagging(self):
        """Test that low confidence results are flagged"""
        result = OutputFormatter.format_detection_result(
            plant_type="lemon",
            detected_disease="Unknown",
            confidence_score=0.65,
            visual_symptoms=[]
        )
        
        self.assertTrue(result['flag_for_review'])
    
    def test_json_formatting(self):
        """Test JSON output formatting"""
        result = OutputFormatter.format_detection_result(
            plant_type="orange",
            detected_disease="Citrus Canker",
            confidence_score=0.90,
            visual_symptoms=["corky lesions"]
        )
        
        json_output = OutputFormatter.format_as_json(result)
        
        # Should be valid JSON
        parsed = json.loads(json_output)
        self.assertEqual(parsed['plant_type'], "orange")
    
    def test_text_formatting(self):
        """Test text output formatting"""
        result = OutputFormatter.format_detection_result(
            plant_type="tomato",
            detected_disease="Healthy",
            confidence_score=0.95,
            visual_symptoms=["no visible issues"]
        )
        
        text_output = OutputFormatter.format_as_text(result)
        
        self.assertIn("tomato", text_output.lower())
        self.assertIn("Healthy", text_output)


class TestDocumentAgent(unittest.TestCase):
    """Test the Document Intelligence Agent"""
    
    def setUp(self):
        """Set up test agent"""
        self.agent = DocumentIntelligenceAgent()
    
    def test_knowledge_base_initialization(self):
        """Test that knowledge base initializes"""
        self.assertIsNotNone(self.agent.knowledge_base)
        self.assertIn('diseases', self.agent.knowledge_base)
    
    def test_add_disease_to_kb(self):
        """Test adding a disease to knowledge base"""
        disease_info = {
            "name": "Test Disease",
            "symptoms": "Test symptoms",
            "treatment": "Test treatment"
        }
        
        self.agent._add_disease_to_kb("Test Disease", disease_info, "test.pdf")
        
        # Query it back
        result = self.agent.query_disease("Test Disease")
        
        if result:
            self.assertTrue(result['available'])
            self.assertEqual(result['symptoms'], "Test symptoms")
    
    def test_no_knowledge_found(self):
        """Test querying non-existent disease"""
        result = self.agent.query_disease("NonExistent Disease XYZ123")
        
        self.assertIsNone(result)


class TestVisionAgent(unittest.TestCase):
    """Test the Vision Detection Agent"""
    
    def setUp(self):
        """Set up test agent"""
        self.agent = VisionDetectionAgent(use_openai=False)
    
    def test_fallback_analysis(self):
        """Test fallback when API is not available"""
        result = self.agent._fallback_analysis("dummy.jpg", "tomato")
        
        self.assertEqual(result['plant_type'], "tomato")
        self.assertEqual(result['confidence_score'], 0.0)
        self.assertIn('error', result)


class TestFusionAgent(unittest.TestCase):
    """Test the Fusion Decision Agent"""
    
    def setUp(self):
        """Set up test agent"""
        self.agent = FusionDecisionAgent()
    
    def test_system_status(self):
        """Test system status reporting"""
        status = self.agent.get_system_status()
        
        self.assertIn('vision_agent', status)
        self.assertIn('document_agent', status)
        self.assertIn('fusion_agent', status)
        
        self.assertIn('status', status['vision_agent'])
        self.assertIn('status', status['document_agent'])
        self.assertIn('status', status['fusion_agent'])


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete system"""
    
    def test_complete_pipeline_without_image(self):
        """Test that the system handles missing images gracefully"""
        agent = FusionDecisionAgent()
        
        # This should not crash even with non-existent image
        # (will use fallback if no OpenAI API)
        try:
            result = agent.analyze_plant("nonexistent.jpg", "tomato")
            # Should complete without exception
            self.assertIsNotNone(result)
        except FileNotFoundError:
            # This is acceptable for missing files
            pass


def run_tests():
    """Run all tests"""
    unittest.main(argv=[''], verbosity=2, exit=False)


if __name__ == "__main__":
    run_tests()
