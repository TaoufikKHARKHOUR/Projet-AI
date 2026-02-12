"""
Vision Detection Agent - Analyzes plant images for disease detection
"""
import os
import base64
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import logging
from PIL import Image
import io

from openai import OpenAI
from config.settings import (
    OPENAI_API_KEY,
    VISION_MODEL,
    CONFIDENCE_THRESHOLD,
    SUPPORTED_PLANTS,
    COMMON_DISEASES,
    USE_OPENAI_VISION,
    MAX_IMAGE_SIZE
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VisionDetectionAgent:
    """
    Agent responsible for analyzing plant images and detecting diseases
    using computer vision.
    """
    
    def __init__(self, use_openai: bool = USE_OPENAI_VISION):
        self.use_openai = use_openai and OPENAI_API_KEY
        
        if self.use_openai:
            self.client = OpenAI(api_key=OPENAI_API_KEY)
            logger.info("Vision Agent initialized with OpenAI Vision API")
        else:
            logger.warning("Vision Agent running without OpenAI - limited functionality")
    
    def _encode_image(self, image_path: str) -> str:
        """Encode image to base64 string"""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def _resize_image_if_needed(self, image_path: str) -> str:
        """Resize image if it exceeds maximum dimensions"""
        img = Image.open(image_path)
        
        if img.size[0] > MAX_IMAGE_SIZE[0] or img.size[1] > MAX_IMAGE_SIZE[1]:
            img.thumbnail(MAX_IMAGE_SIZE, Image.Resampling.LANCZOS)
            
            # Save to temp file
            temp_path = Path(image_path).with_suffix('.resized.jpg')
            img.save(temp_path, 'JPEG', quality=85)
            logger.info(f"Resized image from {img.size} to {MAX_IMAGE_SIZE}")
            return str(temp_path)
        
        return image_path
    
    def _detect_plant_type(self, image_path: str) -> str:
        """
        Detect the type of plant in the image
        Returns: tomato, orange, lemon, or unknown
        """
        # This could be enhanced with a dedicated classifier
        # For now, we'll determine it during disease detection
        return "unknown"
    
    def analyze_image(self, image_path: str, plant_type: Optional[str] = None) -> Dict:
        """
        Analyze a plant image for disease detection
        
        Args:
            image_path: Path to the plant image
            plant_type: Optional plant type hint (tomato, orange, lemon)
            
        Returns:
            Dictionary with detection results
        """
        image_path = self._resize_image_if_needed(image_path)
        
        if not self.use_openai:
            return self._fallback_analysis(image_path, plant_type)
        
        try:
            # Prepare the vision prompt
            prompt = self._create_analysis_prompt(plant_type)
            
            # Encode image
            base64_image = self._encode_image(image_path)
            
            # Call OpenAI Vision API
            response = self.client.chat.completions.create(
                model=VISION_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=800,
                temperature=0.2  # Lower temperature for more consistent results
            )
            
            # Parse the response
            result = self._parse_vision_response(
                response.choices[0].message.content,
                plant_type
            )
            
            logger.info(f"Vision analysis complete: {result['detected_disease']} "
                       f"(confidence: {result['confidence_score']})")
            
            return result
        
        except Exception as e:
            logger.error(f"Error during vision analysis: {e}")
            return {
                "plant_type": plant_type or "unknown",
                "detected_disease": "Error",
                "confidence_score": 0.0,
                "visual_symptoms": [],
                "error": str(e)
            }
    
    def _create_analysis_prompt(self, plant_type: Optional[str] = None) -> str:
        """Create detailed prompt for vision analysis"""
        
        base_prompt = """You are an expert agricultural pathologist analyzing plant images for disease detection.

Analyze this image and provide:

1. **Plant Type**: Identify if this is a tomato, orange, lemon, or other plant.
2. **Disease Detection**: Identify any visible disease or state if the plant is healthy.
3. **Confidence Score**: Rate your confidence from 0.0 to 1.0 (1.0 = completely certain).
4. **Visual Symptoms**: List all visible symptoms (spots, discoloration, rot, mold, deformities, etc.).

"""
        
        if plant_type and plant_type in COMMON_DISEASES:
            diseases_list = ", ".join(COMMON_DISEASES[plant_type])
            base_prompt += f"\nKnown {plant_type} diseases to consider: {diseases_list}\n"
        
        base_prompt += """
Format your response EXACTLY as follows:

PLANT_TYPE: [tomato/orange/lemon/other]
DISEASE: [disease name or "Healthy"]
CONFIDENCE: [0.0-1.0]
SYMPTOMS: [symptom 1] | [symptom 2] | [symptom 3]

Be specific and use agricultural terminology. If uncertain, lower the confidence score."""
        
        return base_prompt
    
    def _parse_vision_response(self, response_text: str, hint_plant_type: Optional[str]) -> Dict:
        """Parse the structured response from vision model"""
        
        result = {
            "plant_type": hint_plant_type or "unknown",
            "detected_disease": "Unknown",
            "confidence_score": 0.5,
            "visual_symptoms": []
        }
        
        lines = response_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            
            if line.startswith("PLANT_TYPE:"):
                plant_type = line.split(":", 1)[1].strip().lower()
                if plant_type in SUPPORTED_PLANTS:
                    result["plant_type"] = plant_type
            
            elif line.startswith("DISEASE:"):
                disease = line.split(":", 1)[1].strip()
                result["detected_disease"] = disease
            
            elif line.startswith("CONFIDENCE:"):
                try:
                    conf_str = line.split(":", 1)[1].strip()
                    confidence = float(conf_str)
                    result["confidence_score"] = max(0.0, min(1.0, confidence))
                except ValueError:
                    logger.warning(f"Could not parse confidence: {line}")
            
            elif line.startswith("SYMPTOMS:"):
                symptoms_str = line.split(":", 1)[1].strip()
                symptoms = [s.strip() for s in symptoms_str.split("|") if s.strip()]
                result["visual_symptoms"] = symptoms
        
        return result
    
    def _fallback_analysis(self, image_path: str, plant_type: Optional[str]) -> Dict:
        """
        Fallback analysis when OpenAI is not available.
        Returns a template result.
        """
        logger.warning("Using fallback analysis - OpenAI not configured")
        
        return {
            "plant_type": plant_type or "unknown",
            "detected_disease": "Unknown - Vision API not configured",
            "confidence_score": 0.0,
            "visual_symptoms": ["Manual review required"],
            "error": "OpenAI Vision API not configured. Please set OPENAI_API_KEY."
        }
    
    def batch_analyze(self, image_paths: List[str], plant_type: Optional[str] = None) -> List[Dict]:
        """
        Analyze multiple images
        
        Args:
            image_paths: List of image paths
            plant_type: Optional plant type hint for all images
            
        Returns:
            List of detection results
        """
        results = []
        
        for i, image_path in enumerate(image_paths, 1):
            logger.info(f"Processing image {i}/{len(image_paths)}: {Path(image_path).name}")
            result = self.analyze_image(image_path, plant_type)
            result["image_path"] = image_path
            results.append(result)
        
        return results


if __name__ == "__main__":
    # Test the vision agent
    import sys
    
    agent = VisionDetectionAgent()
    
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        plant_type = sys.argv[2] if len(sys.argv) > 2 else None
        
        result = agent.analyze_image(image_path, plant_type)
        
        print("\n=== Vision Detection Result ===")
        print(f"Plant: {result['plant_type']}")
        print(f"Disease: {result['detected_disease']}")
        print(f"Confidence: {result['confidence_score']:.2%}")
        print(f"Symptoms: {', '.join(result['visual_symptoms'])}")
    else:
        print("Usage: python vision_agent.py <image_path> [plant_type]")
