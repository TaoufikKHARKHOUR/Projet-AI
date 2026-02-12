"""Package initialization for Agricultural Disease Analysis System"""

__version__ = "1.0.0"
__author__ = "Agricultural AI Team"
__description__ = "Multimodal AI system for plant disease detection and analysis"

from agents.fusion_agent import FusionDecisionAgent
from agents.vision_agent import VisionDetectionAgent
from agents.document_agent import DocumentIntelligenceAgent

__all__ = [
    "FusionDecisionAgent",
    "VisionDetectionAgent", 
    "DocumentIntelligenceAgent"
]
